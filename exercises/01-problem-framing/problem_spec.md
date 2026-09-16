# Problem Specification: Safe Log Cleanup CLI Tool

**Status**: Approved  
**Author**: Developer & Antigravity  
**Date**: 2026-09-16  

---

## 1. Problem Statement & Motivation
- **Context**: Servers accumulate log files over time, creating a risk of disk exhaustion and unexpected system crashes. Ad-hoc shell commands (`rm -rf`) are hazardous and frequently lead to catastrophic accidental deletions.
- **User / System Need**: A safe, standalone CLI utility that scans a designated directory, identifies stale log files based on modification time (`mtime`), and deletes them or previews deletion with a dry-run mode.

---

## 2. In Scope vs. Out of Scope (Non-Goals)
### In Scope
- Local directory scanning for log files matching configurable glob patterns (defaulting to `*.log` and `*.log.gz`).
- Age-based filtering based on file modification timestamp (`mtime`) with a configurable threshold in days (default: `30` days).
- Safety `--dry-run` flag to display candidate files, individual file sizes, and total reclaimable space without modifying disk contents.
- Clear summary metrics on completion: count of files processed/deleted and total disk space freed (human-readable formatting).
- Graceful error handling for missing directories, invalid parameters, and individual file permission denials (warning to stderr and continuation).

### Out of Scope (Non-Goals)
- Remote server orchestration or remote SSH execution (users or tools like Ansible/Fabric handle dispatching).
- Daemon mode, systemd service management, or background cron scheduling (managed via OS schedulers).
- Log compression or archive rotation (handled upstream by tools like `logrotate`).
- Dynamic disk percentage thresholding (e.g. "delete oldest files until disk is under 80% capacity").
- Cloud / S3 log offloading.

---

## 3. Inputs, Outputs, & Contracts
- **Input Parameters / CLI Arguments**:
  - `path` (positional or `--path`, required): Path to the local directory to clean.
  - `--older-than-days` (int, optional, default `30`): Minimum file age in days based on `mtime`. Must be $\ge 0$.
  - `--pattern` (string or list, optional, default `["*.log", "*.log.gz"]`): File patterns to target.
  - `--dry-run` (flag, optional, default `false`): Simulate operations without deleting any files.
- **Expected Outputs / Return Values**:
  - Exit code `0` on successful completion (including clean runs with 0 matching files).
  - Exit code `1` on invalid arguments or missing/inaccessible root directory.
  - Standard Output (`stdout`): Tabular or line-by-line list of targeted files, sizes, and a final summary:
    - Total files deleted (or candidate count in dry-run mode).
    - Total disk space reclaimed (or reclaimable space in dry-run mode).
  - Standard Error (`stderr`): Non-fatal permission warnings per file.
- **Side Effects**:
  - Deletes matching files only when `--dry-run` is absent.
  - Strictly read-only when `--dry-run` is present.

---

## 4. Edge Cases & Error Handling
| Scenario | Expected Behavior / Error Response |
| :--- | :--- |
| Target path does not exist or is not a directory | Exit code `1` with explicit error message on `stderr`. |
| Negative `--older-than-days` value | Exit code `1` with validation error on `stderr`. |
| Zero files match pattern or age criteria | Exit code `0`; output summary reporting `0 files deleted, 0 bytes freed`. |
| Permission denied on individual file | Log warning to `stderr`, skip file, and continue processing remainder. |
| Symlinks inside directory | Do not follow symlinks targeting directories outside root; do not delete arbitrary symlink targets. |
| Subdirectories matching pattern | Ignore directories even if their names end in `.log`; only delete regular files. |

---

## 5. Acceptance Criteria
- [ ] **AC-1**: Given a target directory with log files older and newer than `N` days, when executed with `--older-than-days N`, then only files with `mtime >= N days` matching `*.log` or `*.log.gz` are processed.
- [ ] **AC-2**: Given `--dry-run` is passed, when executed against eligible old log files, then eligible files and total space reclaimable are printed to `stdout`, and no files are removed from disk.
- [ ] **AC-3**: Given `--dry-run` is omitted, when executed against eligible old log files, then eligible files are removed from disk and actual space reclaimed is reported.
- [ ] **AC-4**: Given an invalid directory path or negative `--older-than-days` parameter, the tool exits with code `1` and prints an error message to `stderr`.
- [ ] **AC-5**: Given an individual file with unlinking permission denied, the tool outputs a warning to `stderr`, skips the file, processes remaining files, and exits cleanly.

---

## 6. Verification Target
- Automated unit test suite using `pytest` (e.g., `tests/test_log_cleanup.py`) utilizing `tmp_path` fixtures with simulated modification timestamps (`os.utime`).
