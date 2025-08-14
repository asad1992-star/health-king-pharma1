
Vet Distribution Desktop App - EXE Builder
-----------------------------------------

This archive contains the source for the Vet Distribution desktop application and a GitHub Actions workflow
that will build a Windows EXE (using PyInstaller) and upload it as an artifact.

Two options to get a Windows EXE:

1) GitHub Actions (recommended):
   - Create a new GitHub repository and push the contents of this folder to it.
   - The workflow at .github/workflows/build-windows.yml will run on push and produce an EXE artifact.
   - After the workflow completes, download the artifact (the EXE) from the Actions run.

2) Build locally (requires Python and PyInstaller):
   - pip install -r app/requirements.txt pyinstaller
   - cd app
   - pyinstaller --onefile --name VetDistribution run.py
   - The built EXE will be in dist/VetDistribution.exe

Notes:
 - Building on GitHub Actions uses a Windows runner so produced EXE will be compatible with Windows.
 - If you want, I can prepare the full app source (all pages & assets) before you build or I can run the build for you if you provide a way to receive the EXE.
