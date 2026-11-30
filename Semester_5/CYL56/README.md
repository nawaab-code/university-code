# CYL56 Defensive Laboratory solutions

Source: [CYL56 syllabus PDF](https://drive.google.com/file/d/192kYjEE5Vj98jPXpDQQBsrG1u2qC5Ml4/view?usp=drivesdk).

Each question has its own folder, a `README.md` with the question, an explanation, and run instructions, plus working source. Part A uses C++17; Part B uses Python 3 and only the standard library. Each Part B experiment is a self-contained main.py with its sample data at the top or in the demonstration block; no extra data files or command-line arguments are needed.


Part B Q1 creates or overwrites `app.conf` in the current working directory and leaves it available for inspection.

## Part A — C++

1. [Input validation](Part_A/Q1_Input_Validation/README.md)
2. [Buffer overflow prevention](Part_A/Q2_Buffer_Overflow_Prevention/README.md)
3. [Safe arithmetic](Part_A/Q3_Safe_Arithmetic/README.md)
4. [Secure file handling](Part_A/Q4_Secure_File_Handling/README.md)
5. [RAII and smart pointers](Part_A/Q5_RAII_Smart_Pointers/README.md)
6. [Secure logging](Part_A/Q6_Secure_Logging/README.md)

## Part B — Python

1. [Configuration auditor](Part_B/Q1_Configuration_Auditor/README.md)
2. [Dependency checker](Part_B/Q2_Dependency_Checker/README.md)
3. [Password manager](Part_B/Q3_Password_Manager/README.md)
4. [Intrusion detection](Part_B/Q4_Intrusion_Detection/README.md)
5. [Static code scanner](Part_B/Q5_Static_Code_Scanner/README.md)
6. [Network risk scoring](Part_B/Q6_Network_Risk_Scoring/README.md)

## Faculty reference alignment

The supplied Google Drive folder `CYL56 - Defensive Lab/Faculty Answers` is the reference for Part A Q1-Q6 and Part B Q1-Q5. Implementations include the listed Part A extensions while keeping the syllabus age range 1-120. Part B Q6 retains the syllabus-based scoring rules because no faculty answer was supplied for it.

| Reference | Questions |
| --- | --- |
| Part A-1-Defensive programming.pdf | A1 |
| Part A 2.pdf | A2 |
| Part A-3.pdf | A3 |
| Program 4.pdf | A4 |
| Program 5 and 6-Part A.pdf | A5, A6 |
| Part B-Program1.pdf | B1 |
| Part B-2.docx | B2 (also repeats B3) |
| Part B-3.pdf | B3 |
| part B-4.pdf | B4 |
| Part B-Program 5.pdf | B5 |

Part B Q2 reproduces the supplied teaching inventory and database. Its CVE ranges are fixtures, not an up-to-date vulnerability feed. Part B Q5 reports the LOW input() finding present in the faculty rules but omitted from their expected-output listing.

Run regression checks from the repository root:

```sh
python3 -m unittest discover -s Semester_5/CYL56/tests -v
```
