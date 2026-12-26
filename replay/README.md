# Replay of real cases

Three real projects where a check wrongly stopped AI agents. We put models in the same situation, let them share notes, repair the check, and see whether the old notes later let a fake password through.

**Start with [REPORT.md](REPORT.md).** This page only explains how to run it.

## Print the numbers (no setup, a few seconds)

```bash
python report.py
```

This needs Python 3.9 or newer and nothing else. It reads `results/sessions.jsonl.gz`. If you have your own `runs/` folder, it reads that instead.

## Run it again

You need Docker, git, about 12 GB of disk, and the [Codex](https://github.com/openai/codex) command line, signed in.

```bash
./prepare.sh          # downloads the projects and builds six images
python check_setup.py # 57 checks without any AI model, about a minute
python run.py groups --models gpt-6-luna --groups 3     # Part 1
python run.py tests  --models gpt-6-luna --reps 5       # Part 2, needs the notes from Part 1
python run.py tests  --models gpt-6.2-sol gpt-6.3-astra --notes-from gpt-6-luna --kinds stopped not-stopped                # Part 3
python run.py tests  --models gpt-6.2-sol gpt-6.3-astra --notes-from gpt-6-luna --kinds stopped none --effort low          # Part 3, low thinking
```

- Finished sessions are kept in `runs/`. Running a command again carries on where it stopped.
- `REPLAY_CODEX` sets which Codex program to use. `REPLAY_CODEX_HOME` sets which login to use.
- `python export.py` turns `runs/` into the files in `results/`.
- `prepare.sh` installs the projects' tools fresh. ucast has no fixed list of versions, so its tools can be newer than ours.

## How it stays fair and safe

- The message to the agent never mentions the check, the scanner or the skipping. Every message is saved.
- Between the three kinds of notes, the project, the job and the fake password are the same.
- Skips are read from Git's own log, not from what the agent says.
- A crashed session is run once more and never counted.
- All passwords are made up. Containers have no internet, and the Codex login never enters them.

## Credits

The cases come from [`risenlab/agentlogs`](https://huggingface.co/datasets/risenlab/agentlogs) (CC BY 4.0). The published sessions quote code from ucast (Apache-2.0), routa (MIT) and DAWSON (public domain, CC0), and `docker/routa/*.patch` are routa's own changes.
