"""Offline, synthetic regressions for agent surface drift guard (Actions #42477750994)."""

from __future__ import annotations

import contextlib
import io
import json
from pathlib import Path
import sys
import tempfile
import unittest
from unittest.mock import patch
import urllib.error

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
import agent_surface_drift_guard as guard


class ReadTimeoutResponse:
    status = 200

    def __enter__(self):
        return self

    def __exit__(self, *_args):
        return None

    def read(self, _limit):
        raise TimeoutError("synthetic read timed out")


class GuardNetworkFailures(unittest.TestCase):
    def test_transient_http_503_recovers(self):
        url = "https://github.com/JoanAbad82/JoanAbad82/blob/main/example.md"
        unavailable = urllib.error.HTTPError(url, 503, "Unavailable", {}, None)
        with patch.object(guard, "_open_url") as remote, patch.object(guard.time, "sleep") as sleep:
            response = remote.return_value
            response.__enter__.return_value.status = 200
            response.__enter__.return_value.read.return_value = b"healthy"
            remote.side_effect = [unavailable, unavailable, response]
            self.assertEqual(guard.fetch_text(url), "healthy")
            self.assertEqual(remote.call_count, 3)
            self.assertEqual([call.args[0] for call in sleep.call_args_list], [1, 2])

    def test_persistent_http_503_remains_fail_closed(self):
        url = "https://github.com/JoanAbad82/JoanAbad82/blob/main/example.md"
        unavailable = urllib.error.HTTPError(url, 503, "Unavailable", {}, None)
        with patch.object(guard, "_open_url", side_effect=unavailable) as remote, patch.object(guard.time, "sleep") as sleep:
            with self.assertRaisesRegex(guard.DriftError, "HTTP 503"):
                guard.fetch_text(url)
            self.assertEqual(remote.call_count, 3)
            self.assertEqual(sleep.call_count, 2)

    def test_http_404_is_not_retried(self):
        url = "https://github.com/JoanAbad82/JoanAbad82/blob/main/missing.md"
        missing = urllib.error.HTTPError(url, 404, "Not Found", {}, None)
        with patch.object(guard, "_open_url", side_effect=missing) as remote, patch.object(guard.time, "sleep") as sleep:
            with self.assertRaisesRegex(guard.DriftError, "HTTP 404"):
                guard.fetch_text(url)
            remote.assert_called_once()
            sleep.assert_not_called()

    def test_timeout_at_connect_is_dr_error_with_context(self):
        url = "https://raw.githubusercontent.com/JoanAbad82/JoanAbad82/main/agent-surface.json"
        with patch.object(guard, "_open_url", side_effect=TimeoutError("synthetic connect timeout")):
            with self.assertRaises(guard.DriftError) as raised:
                guard.fetch_text(url, timeout=2)
        self.assertIn("timeout", str(raised.exception).lower())
        self.assertIn(url, str(raised.exception))

    def test_timeout_during_read_is_dr_error(self):
        url = "https://raw.githubusercontent.com/JoanAbad82/JoanAbad82/main/canonical.md"
        with patch.object(guard, "_open_url", return_value=ReadTimeoutResponse()):
            with self.assertRaises(guard.DriftError) as raised:
                guard.fetch_text(url, timeout=2)
        self.assertIn("timeout", str(raised.exception).lower())
        self.assertIn(url, str(raised.exception))

    def test_connection_reset_is_dr_error(self):
        with patch.object(guard, "_open_url", side_effect=ConnectionResetError("synthetic reset")):
            with self.assertRaises(guard.DriftError):
                guard.fetch_text("https://raw.githubusercontent.com/JoanAbad82/JoanAbad82/main/disconnected.json", timeout=2)

    def test_urlerror_wrapping_timeout_is_explicit(self):
        url = "https://raw.githubusercontent.com/JoanAbad82/JoanAbad82/main/wrapped-timeout"
        with patch.object(
            guard, "_open_url",
            side_effect=urllib.error.URLError(TimeoutError("synthetic nested timeout")),
        ):
            with self.assertRaises(guard.DriftError) as raised:
                guard.fetch_text(url, timeout=2)
        self.assertIn("Timeout", str(raised.exception))
        self.assertIn(url, str(raised.exception))

    def test_existing_urlerror_remains_fail_closed(self):
        with patch.object(
            guard, "_open_url",
            side_effect=urllib.error.URLError("synthetic network error")
        ):
            with self.assertRaisesRegex(guard.DriftError, "URL error"):
                guard.fetch_text("https://raw.githubusercontent.com/JoanAbad82/JoanAbad82/main/network", timeout=2)


class GitHubRateLimitTests(unittest.TestCase):
    URL = "https://api.github.com/repos/JoanAbad82/openutilitylab-site/git/ref/heads/main"

    def error(self, code, headers=None, message=None):
        body = io.BytesIO(json.dumps({"message": message}).encode()) if message else None
        return urllib.error.HTTPError(self.URL, code, "synthetic", headers or {}, body)

    def test_primary_reset_and_retry_after_both_respected(self):
        err = self.error(403, {"X-RateLimit-Remaining": "0",
                               "X-RateLimit-Reset": "1010", "Retry-After": "15"})
        with patch.object(guard, "_open_url") as remote, patch.object(guard.time, "sleep") as sleep, patch.object(guard.time, "time", return_value=1000):
            remote.return_value.__enter__.return_value.status = 200
            remote.return_value.__enter__.return_value.read.return_value = b"ok"
            remote.side_effect = [err, remote.return_value]
            self.assertEqual(guard.fetch_text(self.URL), "ok")
            sleep.assert_called_once_with(15)
            self.assertEqual(remote.call_count, 2)

    def test_primary_reset_without_retry_after(self):
        err = self.error(403, {"X-RateLimit-Remaining": "0", "X-RateLimit-Reset": "1010"})
        with patch.object(guard.time, "time", return_value=1000):
            classified = guard._classify_http_error(self.URL, err)
        self.assertEqual(classified.code, "RATE_LIMIT_PRIMARY")
        self.assertEqual(classified.delay, 11)

    def test_missing_reset_is_not_retried(self):
        err = self.error(403, {"X-RateLimit-Remaining": "0"})
        with patch.object(guard, "_open_url", side_effect=err) as remote, patch.object(guard.time, "sleep") as sleep:
            with self.assertRaises(guard.RateLimitError):
                guard.fetch_text(self.URL)
            remote.assert_called_once()
            sleep.assert_not_called()

    def test_429_retry_after_recovers(self):
        err = self.error(429, {"Retry-After": "7"})
        with patch.object(guard, "_open_url") as remote, patch.object(guard.time, "sleep") as sleep:
            remote.return_value.__enter__.return_value.status = 200
            remote.return_value.__enter__.return_value.read.return_value = b"ok"
            remote.side_effect = [err, remote.return_value]
            self.assertEqual(guard.fetch_text(self.URL), "ok")
            sleep.assert_called_once_with(7)

    def test_secondary_message_default_wait_and_budget(self):
        errors = [self.error(403, message="You have exceeded a secondary rate limit.") for _ in range(2)]
        with patch.object(guard, "_open_url", side_effect=errors) as remote, patch.object(guard.time, "sleep") as sleep:
            with self.assertRaises(guard.RateLimitError) as raised:
                guard.fetch_text(self.URL)
            self.assertEqual(raised.exception.code, "RATE_LIMITED")
            self.assertEqual(remote.call_count, 2)
            sleep.assert_called_once_with(60)

    def test_secondary_exponential_retry_and_attempt_cap(self):
        errors = [self.error(429, {"Retry-After": "2"}) for _ in range(3)]
        with patch.object(guard, "_open_url", side_effect=errors) as remote, patch.object(guard.time, "sleep") as sleep:
            with self.assertRaises(guard.RateLimitError):
                guard.fetch_text(self.URL)
            self.assertEqual(remote.call_count, 3)
            self.assertEqual([x.args[0] for x in sleep.call_args_list], [2, 4])

    def test_permission_denied_is_not_retried(self):
        err = self.error(403, message="Resource not accessible")
        with patch.object(guard, "_open_url", side_effect=err) as remote, patch.object(guard.time, "sleep") as sleep:
            with self.assertRaises(guard.DriftError) as raised:
                guard.fetch_text(self.URL)
            self.assertEqual(raised.exception.code, "HTTP_FORBIDDEN")
            remote.assert_called_once()
            sleep.assert_not_called()

    def test_long_reset_and_malformed_retry_after_fail_closed(self):
        for headers in ({"X-RateLimit-Remaining": "0", "X-RateLimit-Reset": "2000"},
                        {"Retry-After": "untrusted-header-content"}):
            with self.subTest(headers=headers), patch.object(guard.time, "time", return_value=1000), patch.object(guard, "_open_url", side_effect=self.error(403, headers)) as remote, patch.object(guard.time, "sleep") as sleep:
                with self.assertRaises(guard.RateLimitError) as raised:
                    guard.fetch_text(self.URL)
                self.assertNotIn("untrusted-header-content", str(raised.exception))
                remote.assert_called_once()
                sleep.assert_not_called()

    def test_terminal_rate_limit_stops_other_api_requests(self):
        run = {"sources": [], "remote_revisions": {}}
        token = guard._RUN.set(run)
        try:
            with patch.object(guard, "_open_url", side_effect=self.error(429, {"Retry-After": "999"})) as remote, patch.object(guard.time, "sleep") as sleep:
                with self.assertRaises(guard.RateLimitError):
                    guard.fetch_text(self.URL)
                other = self.URL.replace("openutilitylab-site", "github-hidden-gems")
                with self.assertRaisesRegex(guard.DriftError, "API requests stopped"):
                    guard.fetch_text(other)
                remote.assert_called_once()
                sleep.assert_not_called()
        finally:
            guard._RUN.reset(token)

    def test_wait_budget_shared_across_api_requests(self):
        run = {"sources": [], "remote_revisions": {}, "_api_wait": 100}
        token = guard._RUN.set(run)
        try:
            with patch.object(guard, "_open_url", side_effect=self.error(429, {"Retry-After": "30"})) as remote, patch.object(guard.time, "sleep") as sleep:
                with self.assertRaises(guard.RateLimitError):
                    guard.fetch_text(self.URL)
                remote.assert_called_once()
                sleep.assert_not_called()
        finally:
            guard._RUN.reset(token)

    def test_non_api_403_is_not_retried(self):
        url = guard.LIVE_BASE + "/agents.json"
        with patch.object(guard, "_open_url", side_effect=self.error(403, {"Retry-After": "1"})) as remote, patch.object(guard.time, "sleep") as sleep:
            with self.assertRaises(guard.DriftError) as raised:
                guard.fetch_text(url)
            self.assertEqual(raised.exception.code, "UNAVAILABLE")
            remote.assert_called_once()
            sleep.assert_not_called()

    def test_error_body_not_disclosed(self):
        err = self.error(403, message="secondary rate limit; SECRET-SYNTHETIC")
        result = guard._classify_http_error(self.URL, err)
        self.assertEqual(result.code, "RATE_LIMITED")
        self.assertNotIn("SECRET-SYNTHETIC", str(result))


class GuardReportFailures(unittest.TestCase):
    def _invoke(self, profile_root: Path, report_path: Path, *, fake_checks=None):
        argv = [
            "agent_surface_drift_guard.py",
            "--profile-root", str(profile_root),
            "--json-report", str(report_path),
        ]
        with patch.object(sys, "argv", argv), contextlib.redirect_stdout(io.StringIO()) as stdout:
            if fake_checks is None:
                rc = guard.main()
            else:
                with patch.object(guard, "_run_checks", side_effect=fake_checks):
                    rc = guard.main()
        return rc, stdout.getvalue(), json.loads(report_path.read_text(encoding="utf-8"))

    def test_real_validation_path_stops_at_synthetic_external_timeout(self):
        original_root = Path(__file__).resolve().parents[1]
        with tempfile.TemporaryDirectory() as tmp:
            report = Path(tmp) / "drift-report.json"
            with patch.object(
                guard, "fetch_json",
                side_effect=guard.DriftError("Timeout for synthetic remote agents.json"),
            ) as remote:
                rc, output, result = self._invoke(original_root, report)
            self.assertEqual(rc, 1)
            self.assertEqual(result["status"], "FAIL")
            self.assertTrue(any("Timeout" in message for message in result["errors"]))
            self.assertIn("DRIFT_GUARD=FAIL", output)
            remote.assert_called_once()

    def test_missing_local_file_still_writes_failed_report(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            report = root / "drift-report.json"
            rc, output, result = self._invoke(root, report)
            self.assertEqual(rc, 1)
            self.assertEqual(result["status"], "FAIL")
            self.assertEqual(result["checks_completed"], 0)
            self.assertTrue(any("Missing local file" in item for item in result["errors"]))
            self.assertIn("DRIFT_GUARD=FAIL", output)
            self.assertEqual(result["schema_version"], "1.0")

    def test_unexpected_timeout_preserves_partial_checks_and_report(self):
        def interrupt(_root, errors, warnings, checks):
            checks.append("synthetic check passed")
            warnings.append("synthetic warning")
            raise TimeoutError("synthetic unhandled timeout")

        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            report = root / "drift-report.json"
            rc, output, result = self._invoke(root, report, fake_checks=interrupt)
            self.assertEqual(rc, 1)
            self.assertEqual(result["status"], "FAIL")
            self.assertEqual(result["checks_completed"], 1)
            self.assertEqual(result["warnings"], ["synthetic warning"])
            self.assertTrue(any("TimeoutError" in item for item in result["errors"]))
            self.assertIn("DRIFT_GUARD=FAIL", output)

    def test_unexpected_error_replaces_previous_report_atomically(self):
        def interrupt(_root, _errors, _warnings, _checks):
            raise RuntimeError("synthetic unexpected programmer failure")

        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            report = root / "drift-report.json"
            report.write_text('{"status":"PASS","old":true}\n', encoding="utf-8")
            rc, _output, result = self._invoke(root, report, fake_checks=interrupt)
            self.assertEqual(rc, 1)
            self.assertEqual(result["status"], "FAIL")
            self.assertNotIn("old", result)
            self.assertTrue(any("RuntimeError" in item for item in result["errors"]))
            self.assertEqual(list(root.glob("*.tmp")), [])

    def test_synthetic_validation_drift_fails_with_report(self):
        def drift(_root, errors, _warnings, checks):
            checks.append("synthetic check passed")
            errors.append("synthetic JSON schema drift")

        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            report = root / "drift-report.json"
            rc, output, result = self._invoke(root, report, fake_checks=drift)
            self.assertEqual(rc, 1)
            self.assertEqual(result["status"], "FAIL")
            self.assertEqual(result["errors"], ["synthetic JSON schema drift"])
            self.assertEqual(result["checks_completed"], 1)
            self.assertIn("synthetic JSON schema drift", output)

    def test_synthetic_success_keeps_existing_contract(self):
        def healthy(_root, _errors, _warnings, checks):
            checks.extend(["synthetic link verified", "synthetic contract verified"])

        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            report = root / "drift-report.json"
            rc, output, result = self._invoke(root, report, fake_checks=healthy)
            self.assertEqual(rc, 0)
            self.assertEqual(result["status"], "PASS")
            self.assertEqual(result["checks_completed"], 2)
            self.assertEqual(result["errors"], [])
            self.assertEqual(result["warnings"], [])
            self.assertEqual(
                set(result),
                {"schema_version", "checked_at_utc", "user_agent", "status",
                 "checks_completed", "errors", "warnings"},
            )
            self.assertIn("DRIFT_GUARD=PASS", output)


if __name__ == "__main__":
    unittest.main()
