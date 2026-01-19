#!/usr/bin/env python3
"""
Focus Mode CLI - Kill distracting applications for a focused work session.
"""

import argparse
import sys
import time
import signal
import subprocess
from typing import List, Dict, Optional
from datetime import datetime, timedelta

try:
    import psutil
except ImportError:
    print("Error: psutil is required. Install it with: pip install psutil")
    sys.exit(1)


class FocusMode:
    """Manages focus mode by killing and optionally restarting applications."""
    
    # Default applications to kill
    DEFAULT_APPS = {
        'slack': ['Slack', 'slack'],
        'discord': ['Discord', 'discord']
    }
    
    def __init__(self, apps: Optional[Dict[str, List[str]]] = None):
        """
        Initialize FocusMode.
        
        Args:
            apps: Dictionary mapping app names to process name patterns.
                  If None, uses DEFAULT_APPS.
        """
        self.apps = apps or self.DEFAULT_APPS
        self.killed_processes: Dict[str, List[Dict]] = {}
        self.start_time: Optional[datetime] = None
        self.duration: Optional[int] = None
        
    def find_processes(self, app_name: str, patterns: List[str]) -> List[Dict]:
        """
        Find all running processes matching the given patterns.
        
        Args:
            app_name: Name of the application
            patterns: List of process name patterns to match
            
        Returns:
            List of dictionaries containing process info
        """
        found_processes = []
        
        for proc in psutil.process_iter(['pid', 'name', 'cmdline']):
            try:
                proc_name = proc.info['name'].lower()
                cmdline = ' '.join(proc.info['cmdline'] or []).lower()
                
                for pattern in patterns:
                    pattern_lower = pattern.lower()
                    if pattern_lower in proc_name or pattern_lower in cmdline:
                        found_processes.append({
                            'pid': proc.info['pid'],
                            'name': proc.info['name'],
                            'cmdline': proc.info['cmdline'],
                            'app': app_name
                        })
                        break  # Avoid duplicates
            except (psutil.NoSuchProcess, psutil.AccessDenied, psutil.ZombieProcess):
                continue
                
        return found_processes
    
    def kill_processes(self, verbose: bool = True) -> Dict[str, int]:
        """
        Kill all processes for configured applications.
        
        Args:
            verbose: Whether to print verbose output
            
        Returns:
            Dictionary mapping app names to count of killed processes
        """
        killed_counts = {}
        
        for app_name, patterns in self.apps.items():
            processes = self.find_processes(app_name, patterns)
            
            if not processes:
                if verbose:
                    print(f"✓ {app_name.capitalize()}: No running processes found")
                killed_counts[app_name] = 0
                continue
            
            killed = []
            for proc_info in processes:
                try:
                    proc = psutil.Process(proc_info['pid'])
                    proc.terminate()  # Try graceful termination first
                    killed.append(proc_info)
                except (psutil.NoSuchProcess, psutil.AccessDenied) as e:
                    if verbose:
                        print(f"⚠ Could not kill {proc_info['name']} (PID {proc_info['pid']}): {e}")
                    continue
            
            # Wait a bit, then force kill if still running
            time.sleep(0.5)
            for proc_info in killed:
                try:
                    proc = psutil.Process(proc_info['pid'])
                    if proc.is_running():
                        proc.kill()  # Force kill
                except (psutil.NoSuchProcess, psutil.AccessDenied):
                    pass
            
            self.killed_processes[app_name] = killed
            killed_counts[app_name] = len(killed)
            
            if verbose:
                if killed:
                    print(f"✓ {app_name.capitalize()}: Killed {len(killed)} process(es)")
                    for p in killed:
                        print(f"  - {p['name']} (PID {p['pid']})")
                else:
                    print(f"✓ {app_name.capitalize()}: No processes to kill")
        
        return killed_counts
    
    def start_focus_mode(self, duration_minutes: int = 25, verbose: bool = True) -> None:
        """
        Start focus mode for the specified duration.
        
        Args:
            duration_minutes: Duration in minutes (default: 25)
            verbose: Whether to print verbose output
        """
        if verbose:
            print(f"\n🎯 Starting Focus Mode for {duration_minutes} minutes...")
            print("=" * 50)
        
        self.start_time = datetime.now()
        self.duration = duration_minutes
        
        # Kill processes
        killed_counts = self.kill_processes(verbose=verbose)
        
        total_killed = sum(killed_counts.values())
        if total_killed == 0:
            if verbose:
                print("\n⚠ No processes were killed. Applications may not be running.")
        else:
            if verbose:
                print(f"\n✓ Successfully killed {total_killed} process(es)")
        
        # Wait for the duration
        if verbose:
            end_time = self.start_time + timedelta(minutes=duration_minutes)
            print(f"\n⏰ Focus mode active until {end_time.strftime('%H:%M:%S')}")
            print("   Press Ctrl+C to exit early\n")
        
        try:
            self._wait_with_progress(duration_minutes, verbose)
        except KeyboardInterrupt:
            if verbose:
                print("\n\n⚠ Focus mode interrupted by user")
            return
        
        if verbose:
            print(f"\n✓ Focus mode completed! ({duration_minutes} minutes elapsed)")
    
    def _wait_with_progress(self, duration_minutes: int, verbose: bool) -> None:
        """
        Wait for the duration with progress updates.
        
        Args:
            duration_minutes: Duration in minutes
            verbose: Whether to print progress
        """
        total_seconds = duration_minutes * 60
        elapsed = 0
        
        while elapsed < total_seconds:
            remaining = total_seconds - elapsed
            remaining_minutes = remaining // 60
            remaining_seconds = remaining % 60
            
            if verbose and elapsed % 60 == 0:  # Update every minute
                print(f"⏳ {remaining_minutes:02d}:{remaining_seconds:02d} remaining...", end='\r')
            
            time.sleep(1)
            elapsed += 1
        
        if verbose:
            print()  # New line after progress
    
    def get_status(self) -> Dict:
        """
        Get current status of focus mode.
        
        Returns:
            Dictionary with status information
        """
        if not self.start_time or not self.duration:
            return {'active': False, 'message': 'Focus mode not started'}
        
        elapsed = datetime.now() - self.start_time
        remaining = timedelta(minutes=self.duration) - elapsed
        
        if remaining.total_seconds() <= 0:
            return {'active': False, 'message': 'Focus mode completed'}
        
        return {
            'active': True,
            'start_time': self.start_time.isoformat(),
            'elapsed_minutes': int(elapsed.total_seconds() / 60),
            'remaining_minutes': int(remaining.total_seconds() / 60),
            'killed_processes': {
                app: len(procs) for app, procs in self.killed_processes.items()
            }
        }


def main():
    """Main CLI entry point."""
    parser = argparse.ArgumentParser(
        description='Focus Mode CLI - Kill distracting applications for focused work',
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  focus_mode                    # Start 25-minute focus mode (default)
  focus_mode -d 30              # Start 30-minute focus mode
  focus_mode -d 60 --apps slack # Only kill Slack for 60 minutes
  focus_mode --status           # Check if focus mode is active
        """
    )
    
    parser.add_argument(
        '-d', '--duration',
        type=int,
        default=25,
        help='Duration in minutes (default: 25)'
    )
    
    parser.add_argument(
        '--apps',
        nargs='+',
        choices=['slack', 'discord', 'all'],
        default=['all'],
        help='Applications to kill (default: all)'
    )
    
    parser.add_argument(
        '--status',
        action='store_true',
        help='Check focus mode status'
    )
    
    parser.add_argument(
        '-q', '--quiet',
        action='store_true',
        help='Quiet mode (minimal output)'
    )
    
    args = parser.parse_args()
    
    # Configure apps to kill
    apps_to_kill = {}
    if 'all' in args.apps:
        apps_to_kill = FocusMode.DEFAULT_APPS.copy()
    else:
        for app in args.apps:
            if app in FocusMode.DEFAULT_APPS:
                apps_to_kill[app] = FocusMode.DEFAULT_APPS[app]
    
    if not apps_to_kill:
        print("Error: No valid applications specified")
        sys.exit(1)
    
    # Create FocusMode instance
    focus_mode = FocusMode(apps=apps_to_kill)
    
    # Handle status check
    if args.status:
        status = focus_mode.get_status()
        if status['active']:
            print(f"✓ Focus mode is active")
            print(f"  Started: {status['start_time']}")
            print(f"  Elapsed: {status['elapsed_minutes']} minutes")
            print(f"  Remaining: {status['remaining_minutes']} minutes")
            print(f"  Killed processes: {status['killed_processes']}")
        else:
            print(f"ℹ {status['message']}")
        return
    
    # Start focus mode
    try:
        focus_mode.start_focus_mode(
            duration_minutes=args.duration,
            verbose=not args.quiet
        )
    except KeyboardInterrupt:
        if not args.quiet:
            print("\n\nFocus mode interrupted")
        sys.exit(0)
    except Exception as e:
        print(f"Error: {e}", file=sys.stderr)
        sys.exit(1)


if __name__ == '__main__':
    main()
