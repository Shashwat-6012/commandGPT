import subprocess
from agent_framework import tool

class PowerShellTools:
    def __init__(self):
        pass

    @tool(approval_mode="never_require")
    def run_powershell_command(command: str) -> dict:
        """
        Executes a single PowerShell command and returns the result.

        :param command: PowerShell command as a string
        :return: dict containing stdout, stderr, and return_code
        """
        try:
            result = subprocess.run(
                ["powershell", "-NoProfile", "-Command", command],
                capture_output=True,
                text=True,
                check=False  # Don't raise exception on non-zero exit
            )

            return {
                "stdout": result.stdout.strip(),
                "stderr": result.stderr.strip(),
                "return_code": result.returncode
            }

        except Exception as e:
            return {
                "stdout": "",
                "stderr": str(e),
                "return_code": -1
            }