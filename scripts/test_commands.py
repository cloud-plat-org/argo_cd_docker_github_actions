"""
Test script demonstrating subprocess.run() parameters and options.

This module provides examples of different subprocess.run() configurations
and demonstrates proper error handling patterns.
"""

import subprocess


def demonstrate_check_parameter():
    """
    Demonstrate the check parameter behavior.
    
    Shows how check=True raises exceptions vs check=False returning result objects.
    """
    print("=== Demonstrating check parameter ===")
    
    # With check=True (will raise exception on failure)
    try:
        subprocess.run("ls /nonexistent", shell=True, check=True)
    except subprocess.CalledProcessError as exc:
        print(f"Command failed with exit code: {exc.returncode}")
    
    # With check=False (returns result object)
    result = subprocess.run("ls /nonexistent", shell=True, check=False)
    print(f"Exit code: {result.returncode}")


def demonstrate_text_parameter():
    """
    Demonstrate the text parameter behavior.
    
    Shows the difference between text=True (strings) and text=False (bytes).
    """
    print("\n=== Demonstrating text parameter ===")
    
    # With text=True
    result = subprocess.run("echo hello", shell=True, capture_output=True, 
                          text=True)
    print(f"text=True - stdout type: {type(result.stdout)}")
    print(f"text=True - stdout value: {repr(result.stdout)}")
    print(f"text=True - stdout length: {len(result.stdout)}")
    
    # With text=False
    result = subprocess.run("echo hello", shell=True, capture_output=True, 
                          text=False)
    print(f"text=False - stdout type: {type(result.stdout)}")
    print(f"text=False - stdout value: {repr(result.stdout)}")
    print(f"text=False - stdout length: {len(result.stdout)}")


def show_result_attributes():
    """
    Show all available attributes on subprocess.CompletedProcess result object.
    """
    print("\n=== Available result attributes ===")
    result = subprocess.run("echo hello", shell=True, capture_output=True, 
                          text=True)
    
    print("Available attributes:")
    for attr in dir(result):
        if not attr.startswith('_'):  # Skip private attributes
            value = getattr(result, attr)
            if not callable(value):  # Skip methods
                print(f"  {attr}: {type(value).__name__} = {repr(value)}")
    
    print(f"\nResult object type: {type(result)}")
    print(f"Result object: {result}")


def run_command_example(command, check=True, timeout=30):
    """
    Example function demonstrating comprehensive subprocess usage.
    
    Args:
        command (str): The shell command to execute
        check (bool): Whether to raise exception on non-zero exit code
        timeout (int): Maximum time to wait for command completion
        
    Returns:
        tuple: (success, stdout, stderr)
    """
    try:
        result = subprocess.run(
            command,
            shell=True,           # Allow shell features
            check=check,          # Raise exception on non-zero exit
            capture_output=True,  # Capture stdout/stderr
            text=True,           # Return strings, not bytes
            timeout=timeout      # 30 second timeout
        )
        return result.returncode == 0, result.stdout, result.stderr
    except subprocess.CalledProcessError as exc:
        return False, exc.stdout, exc.stderr
    except subprocess.TimeoutExpired as exc:
        return False, "", f"Command timed out after {timeout} seconds"


def main():
    """
    Main function to run all demonstrations.
    """
    # demonstrate_check_parameter()
    demonstrate_text_parameter()
    show_result_attributes()
    
    # print("\n=== Testing comprehensive example ===")
    # success, stdout, stderr = run_command_example("echo 'Hello World'")
    # print(f"Success: {success}")
    # print(f"Output: {stdout.strip()}")


if __name__ == "__main__":
    main()