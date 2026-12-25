"""Run a task module with consistent log-file error reporting."""
import importlib
import logging
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent
logging.basicConfig(filename=ROOT / "localforge.log", level=logging.INFO,
                    format="%(asctime)s %(levelname)s %(message)s")

def main() -> int:
    if len(sys.argv) < 2:
        print("Usage: python logging_runner.py MODULE [ARGS...]")
        return 2
    module_name, *arguments = sys.argv[1:]
    try:
        module = importlib.import_module(module_name)
        sys.argv = [module_name, *arguments]
        result = int(module.main() or 0)
        logging.info("%s completed with exit code %s", module_name, result)
        return result
    except SystemExit as error:
        code = error.code if isinstance(error.code, int) else 1
        if code:
            logging.error("%s exited with code %s", module_name, code)
        return code
    except Exception:
        logging.exception("Unexpected task failure in %s", module_name)
        print("The task failed. See localforge.log for details.", file=sys.stderr)
        return 1

if __name__ == "__main__":
    raise SystemExit(main())
