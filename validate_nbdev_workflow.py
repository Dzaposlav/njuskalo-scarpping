import subprocess
import sys

def run_workflow():
    print("Running nbdev export...")
    export = subprocess.run(["poetry", "run", "nbdev_export"], capture_output=True, text=True)
    if export.returncode != 0:
        print(f"Export failed: {export.stderr}")
        return False
    print("Export successful")

    print("Running nbdev test...")
    test_nbdev = subprocess.run(["poetry", "run", "nbdev_test"], capture_output=True, text=True)
    if test_nbdev.returncode != 0:
        print(f"nbdev_test failed: {test_nbdev.stderr}")
        return False
    print("nbdev_test successful")

    print("Running pytest...")
    test_pytest = subprocess.run(["poetry", "run", "pytest"], capture_output=True, text=True)
    if test_pytest.returncode != 0:
        print(f"pytest failed: {test_pytest.stderr}")
        return False
    print("pytest successful")

    print("Running nbdev docs...")
    docs = subprocess.run(["poetry", "run", "nbdev_docs"], capture_output=True, text=True)
    if docs.returncode != 0:
        print(f"nbdev_docs failed: {docs.stderr}")
        return False
    print("nbdev_docs successful")

    return True

if __name__ == "__main__":
    success = run_workflow()
    sys.exit(0 if success else 1)