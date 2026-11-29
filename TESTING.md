# How to Test the Framework

Anyone can reproduce the tests in this repository. The framework is licensed under CC BY-SA 4.0, and the test materials are the prompts in `case-studies/gorilla/`.

## What is claimed

- **Within one checkpoint:** composition, framing, lighting and style repeat across runs with the same prompt.
- **Across checkpoints:** composition and style are controlled by the prompt, but the identity of the subject (fur pattern, face, markings) does **not** carry over. Each checkpoint produces its own version of the subject.

Anything beyond these two statements is not claimed. If your results contradict them, please report it.

## Materials

1. The prompt files: `case-studies/gorilla/prompt-12482.txt` and `case-studies/gorilla/prompt-5371.txt`. Use the text exactly as written.
2. A generator and checkpoint of your choice. Record the name and version.
3. Fixed settings for every run: resolution, aspect ratio, and any setting that changes the output. Do not change them between runs.

## Procedure

1. Choose at least two checkpoints.
2. For each checkpoint, run the same prompt **three times**.
3. Keep every output, including the ones you dislike. Do not discard runs before scoring.
4. Score each image against the checklist below, without looking at the reference images in this repository.
5. Fill in the results table and send it back with the file names.

## Checklist (per image)

| Item | Question | Yes / No |
| :--- | :--- | :---: |
| Subject | Is the subject the same type of animal described in the prompt? | |
| Pose and framing | Does the framing match the prompt (distance, angle, pose)? | |
| Composition | Is the subject placed where the prompt says? | |
| Lighting | Does the light direction and quality match the prompt? | |
| Palette | Do the colors match the prompt? | |
| Texture | Does the fur or surface match the description? | |
| Identity within run | Across the three runs of the same checkpoint, is the individual's face, fur pattern and markings the same? | |
| Identity across checkpoints | Compared with the other checkpoint, is the individual the same? | |

## Results template

| Generator and version | Checkpoint | Run | Composition | Lighting | Identity within run | File name |
| :--- | :--- | :---: | :---: | :---: | :---: | :--- |
| | | 1 | | | | |
| | | 2 | | | | |
| | | 3 | | | | |

## Reporting

Send the completed table, the generator name and version, the date, and the file names. Failures count as results. A test that shows where the framework breaks is as useful as one that shows where it holds.
