# Cyber security portfolio

Two practical investigations into how to interpret technical evidence.

## [Network flow triage · Python](https://github.com/LAMAMBAFREAK13/LAMAMBAFREAK13/tree/main/flow-triage)

Can connection timing distinguish a suspicious callback from a scheduled health check? A small Python tool flags two recurring connections in synthetic traffic. One is a legitimate monitoring process. The walkthrough explains what to check next.

[Read the code](https://github.com/LAMAMBAFREAK13/LAMAMBAFREAK13/blob/main/flow-triage/triage.py) · [Review four unit tests](https://github.com/LAMAMBAFREAK13/LAMAMBAFREAK13/blob/main/flow-triage/test_triage.py)

## [Diagnosing a failed build · Jenkins and Node.js](https://github.com/LAMAMBAFREAK13/LAMAMBAFREAK13/tree/main/jenkins-case-study)

Git checkout succeeded, but the pipeline stopped before testing. This case study explains what exit code 127 reveals, why the skipped audit matters and how to verify the proposed fix.

## Run the Python example

From the root of the downloaded repository, use Python 3.11 or later. No extra packages are required.

```sh
cd flow-triage
python triage.py
python -m unittest -v
```
