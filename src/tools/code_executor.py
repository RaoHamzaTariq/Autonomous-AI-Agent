import subprocess
import sys
import tempfile
import os


class CodeExecutorTool:
    def execute_code(self, code: str, language: str="python") -> str:
        """
        The tool used to execute code and give the response
        Args:
        code:str
        return output
        """
        if language.lower() == "python":
            return self._execute_python(code)
        elif language.lower() == "javascript":
            return self._execute_javascript(code)
        else:
            return f"Error: Language '{language}' not supported. Only Python and JavaScript are allowed."

    def _execute_python(self, code: str) -> str:
        try:
            with tempfile.NamedTemporaryFile("w", delete=False, suffix=".py") as tmp:
                tmp.write(code)
                tmp_filename = tmp.name

            result = subprocess.run(
                [sys.executable, tmp_filename],
                capture_output=True,
                text=True,
                timeout=5,
            )
            os.remove(tmp_filename)

            if result.returncode == 0:
                return f"Python Output:\n{result.stdout}"
            else:
                return f"Python Error:\n{result.stderr}"
        except Exception as e:
            return f"Exception occurred while executing Python code: {str(e)}"

    # def _execute_javascript(self, code: str) -> str:
    #     try:
    #         with tempfile.NamedTemporaryFile("w", delete=False, suffix=".js") as tmp:
    #             tmp.write(code)
    #             tmp_filename = tmp.name

    #         result = subprocess.run(
    #             ["node", tmp_filename],
    #             capture_output=True,
    #             text=True,
    #             timeout=5,
    #         )
    #         os.remove(tmp_filename)

    #         if result.returncode == 0:
    #             return f"JavaScript Output:\n{result.stdout}"
    #         else:
    #             return f"JavaScript Error:\n{result.stderr}"
    #     except Exception as e:
    #         return f"Exception occurred while executing JavaScript code: {str(e)}"

def code_executor(code:str):
    code_tool = CodeExecutorTool()
    return code_tool.execute_code(code)
