#!/usr/bin/env python3
"""
Simple test runner for Focus Mode CLI.
Performs basic validation and integration tests.
"""

import sys
import time
from unittest.mock import Mock, patch, MagicMock

def test_imports():
    """Test that all required modules can be imported."""
    print("Testing imports...")
    try:
        import psutil
        from focus_mode import FocusMode
        print("✓ All imports successful")
        return True
    except ImportError as e:
        print(f"✗ Import error: {e}")
        return False

def test_class_instantiation():
    """Test that FocusMode class can be instantiated."""
    print("\nTesting class instantiation...")
    try:
        from focus_mode import FocusMode
        fm = FocusMode()
        print("✓ FocusMode instantiated successfully")
        return True
    except Exception as e:
        print(f"✗ Instantiation error: {e}")
        return False

def test_custom_apps():
    """Test custom apps configuration."""
    print("\nTesting custom apps configuration...")
    try:
        from focus_mode import FocusMode
        custom_apps = {
            'test_app': ['test', 'TestApp']
        }
        fm = FocusMode(apps=custom_apps)
        assert fm.apps == custom_apps
        print("✓ Custom apps configuration works")
        return True
    except Exception as e:
        print(f"✗ Custom apps error: {e}")
        return False

def test_find_processes_mock():
    """Test process finding logic with mocked processes."""
    print("\nTesting process finding (mocked)...")
    try:
        from focus_mode import FocusMode
        
        # Mock psutil.process_iter
        mock_proc = MagicMock()
        mock_proc.info = {
            'pid': 12345,
            'name': 'Slack',
            'cmdline': ['/Applications/Slack.app']
        }
        mock_proc.info.__getitem__ = lambda self, key: self[key]
        
        with patch('focus_mode.psutil.process_iter', return_value=[mock_proc]):
            fm = FocusMode()
            processes = fm.find_processes('slack', ['Slack', 'slack'])
            # Should find the mocked process
            print(f"✓ Process finding works (found {len(processes)} process(es))")
            return True
    except Exception as e:
        print(f"✗ Process finding error: {e}")
        import traceback
        traceback.print_exc()
        return False

def test_status():
    """Test status functionality."""
    print("\nTesting status functionality...")
    try:
        from focus_mode import FocusMode
        fm = FocusMode()
        
        # Test status when not started
        status = fm.get_status()
        assert not status['active']
        print("✓ Status check works (inactive state)")
        
        return True
    except Exception as e:
        print(f"✗ Status error: {e}")
        return False

def test_help_message():
    """Test that help message can be displayed."""
    print("\nTesting help message...")
    try:
        import subprocess
        result = subprocess.run(
            [sys.executable, 'focus_mode.py', '--help'],
            capture_output=True,
            text=True,
            timeout=5
        )
        if result.returncode == 0 and 'Focus Mode CLI' in result.stdout:
            print("✓ Help message works")
            return True
        else:
            print("✗ Help message test failed")
            return False
    except Exception as e:
        print(f"✗ Help message error: {e}")
        return False

def test_invalid_args():
    """Test handling of invalid arguments."""
    print("\nTesting invalid arguments...")
    try:
        import subprocess
        result = subprocess.run(
            [sys.executable, 'focus_mode.py', '--invalid-arg'],
            capture_output=True,
            text=True,
            timeout=5
        )
        # Should exit with non-zero code
        if result.returncode != 0:
            print("✓ Invalid arguments handled correctly")
            return True
        else:
            print("✗ Invalid arguments not handled")
            return False
    except Exception as e:
        print(f"✗ Invalid args test error: {e}")
        return False

def run_all_tests():
    """Run all tests and report results."""
    print("=" * 50)
    print("Focus Mode CLI - Test Runner")
    print("=" * 50)
    
    tests = [
        test_imports,
        test_class_instantiation,
        test_custom_apps,
        test_find_processes_mock,
        test_status,
        test_help_message,
        test_invalid_args,
    ]
    
    results = []
    for test in tests:
        try:
            result = test()
            results.append(result)
        except Exception as e:
            print(f"✗ Test {test.__name__} crashed: {e}")
            results.append(False)
    
    print("\n" + "=" * 50)
    print("Test Results")
    print("=" * 50)
    
    passed = sum(results)
    total = len(results)
    
    print(f"Passed: {passed}/{total}")
    
    if passed == total:
        print("✓ All tests passed!")
        return 0
    else:
        print("✗ Some tests failed")
        return 1

if __name__ == '__main__':
    sys.exit(run_all_tests())
