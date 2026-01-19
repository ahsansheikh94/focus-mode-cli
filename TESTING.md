# Testing Guide for Focus Mode CLI

This guide provides comprehensive testing instructions and examples for the Focus Mode CLI.

## Table of Contents

1. [Prerequisites](#prerequisites)
2. [Unit Testing](#unit-testing)
3. [Integration Testing](#integration-testing)
4. [Manual Testing](#manual-testing)
5. [Test Scenarios](#test-scenarios)
6. [Troubleshooting Tests](#troubleshooting-tests)

## Prerequisites

Before running tests, ensure:

1. Dependencies are installed:
   ```bash
   pip install -r requirements.txt
   ```

2. For unit tests, install pytest (optional but recommended):
   ```bash
   pip install pytest pytest-cov
   ```

## Unit Testing

### Running Unit Tests

The test suite can be run with pytest:

```bash
pytest test_focus_mode.py -v
```

Or with coverage:

```bash
pytest test_focus_mode.py --cov=focus_mode --cov-report=html
```

### Test File Structure

Create `test_focus_mode.py` with the following structure:

```python
import pytest
import time
from unittest.mock import Mock, patch, MagicMock
from focus_mode import FocusMode
```

## Integration Testing

### Test Script

A simple test script (`test_runner.py`) is provided to run basic integration tests.

Run it with:
```bash
python test_runner.py
```

## Manual Testing

### Test Scenario 1: Basic Functionality

**Objective**: Verify the tool can kill Slack and Discord processes.

**Steps**:
1. Open Slack and Discord applications
2. Verify they're running:
   ```bash
   ps aux | grep -i slack
   ps aux | grep -i discord
   ```
3. Run focus mode for 1 minute:
   ```bash
   python focus_mode.py -d 1
   ```
4. Verify processes are killed:
   ```bash
   ps aux | grep -i slack
   ps aux | grep -i discord
   ```
5. Wait for the timer to complete

**Expected Result**: 
- Processes are killed immediately
- Timer runs for 1 minute
- Applications remain closed after completion

### Test Scenario 2: Selective Application Killing

**Objective**: Test killing only one application.

**Steps**:
1. Open both Slack and Discord
2. Run focus mode for only Slack:
   ```bash
   python focus_mode.py -d 1 --apps slack
   ```
3. Verify:
   - Slack is killed
   - Discord is still running

**Expected Result**: Only Slack is killed, Discord continues running.

### Test Scenario 3: No Applications Running

**Objective**: Test behavior when target applications aren't running.

**Steps**:
1. Ensure Slack and Discord are closed
2. Run focus mode:
   ```bash
   python focus_mode.py -d 1
   ```

**Expected Result**: 
- Tool reports no processes found
- Timer still runs normally
- No errors occur

### Test Scenario 4: Early Exit

**Objective**: Test interrupting focus mode with Ctrl+C.

**Steps**:
1. Start focus mode:
   ```bash
   python focus_mode.py -d 5
   ```
2. Wait a few seconds
3. Press `Ctrl+C`

**Expected Result**: 
- Focus mode exits immediately
- Applications remain closed
- No errors occur

### Test Scenario 5: Custom Duration

**Objective**: Test different duration values.

**Steps**:
1. Test with 5 minutes:
   ```bash
   python focus_mode.py -d 5
   ```
2. Test with 60 minutes:
   ```bash
   python focus_mode.py -d 60
   ```
3. Test with 1 minute (quick test):
   ```bash
   python focus_mode.py -d 1
   ```

**Expected Result**: Timer runs for the exact specified duration.

### Test Scenario 6: Quiet Mode

**Objective**: Test quiet mode output.

**Steps**:
1. Run with quiet flag:
   ```bash
   python focus_mode.py -d 1 -q
   ```

**Expected Result**: Minimal output, no progress updates.

### Test Scenario 7: Status Check

**Objective**: Test status checking (note: status is per-session, not persistent).

**Steps**:
1. Check status when not running:
   ```bash
   python focus_mode.py --status
   ```

**Expected Result**: Reports that focus mode is not active.

### Test Scenario 8: Help Message

**Objective**: Verify help message displays correctly.

**Steps**:
1. Run:
   ```bash
   python focus_mode.py --help
   ```

**Expected Result**: Comprehensive help message with all options.

## Test Scenarios

### Edge Cases

1. **Negative Duration**: 
   ```bash
   python focus_mode.py -d -5
   ```
   Should handle gracefully or show error.

2. **Zero Duration**:
   ```bash
   python focus_mode.py -d 0
   ```
   Should complete immediately.

3. **Very Long Duration**:
   ```bash
   python focus_mode.py -d 9999
   ```
   Should handle without issues.

4. **Invalid App Name**:
   ```bash
   python focus_mode.py --apps invalid
   ```
   Should show error or help message.

### Performance Tests

1. **Multiple Rapid Starts**: Start and stop focus mode multiple times quickly
2. **Concurrent Instances**: Try running multiple instances (should handle gracefully)

## Automated Test Script

A simple automated test script is provided. Run it with:

```bash
python test_runner.py
```

This script performs:
- Import validation
- Basic class instantiation
- Process finding logic (mock)
- Error handling tests

## Testing Checklist

Before considering the tool production-ready, verify:

- [ ] Can kill Slack when running
- [ ] Can kill Discord when running
- [ ] Handles missing applications gracefully
- [ ] Timer works correctly for various durations
- [ ] Ctrl+C exits cleanly
- [ ] Quiet mode works
- [ ] Selective app killing works
- [ ] Help message is clear
- [ ] No errors with invalid inputs
- [ ] Works on macOS (primary target)
- [ ] Process detection is accurate

## Troubleshooting Tests

### Tests Fail with Permission Errors

- Run tests without sudo (they should handle permission errors gracefully)
- Ensure test user has permission to list processes

### Tests Can't Find Processes

- Ensure test applications are actually running
- Check process names match expected patterns
- Use `ps aux | grep -i <app>` to verify

### Import Errors

- Ensure you're in the correct directory
- Verify `psutil` is installed: `pip install psutil`
- Check Python version: `python --version` (should be 3.7+)

## Continuous Testing

For development, consider:

1. **Watch Mode**: Use a file watcher to run tests on changes
2. **Pre-commit Hooks**: Run tests before commits
3. **CI/CD**: Integrate with GitHub Actions or similar

## Test Coverage Goals

Aim for:
- Core functionality: 100%
- Error handling: 90%+
- Edge cases: 80%+

## Notes

- Some tests require actual applications to be running
- Process killing tests will close applications (use test/dummy apps if possible)
- Timer tests can be slow; use short durations for quick iteration
- Status checking is session-based, not persistent across script runs
