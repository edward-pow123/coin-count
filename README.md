# Coin-count

## Overview
A Python program that helps keep track of coin bags collected by volunteers. It checks each bag by weight, records who counted it and keeps a running total of the money.

## How It Works
The program has four main menu options:
#### 1. Adding a bag of coins
- The user enters their name, the coin type and the weight of the bag.
- The weight is compared with the expected weight for that coin type.
- If the weight is wrong, the program says roughly how many coins are missing or extra.
- The total bags counted, total money earned, volunteer data and a record of correct bags entered is uploaded to the `.CSV` files.
#### 2. Viewing totals
- The data from the totals.CSV is opened and read.
- The program outputs the bags counted (including the incorrect counted ones).
- The program outputs the total money is earned.
```text
Total money earned = 0
Total bags counted = 0
```
#### 3. Volunteer data
- The data from `volunteers.csv` is loaded.
- The percentage of bags correct is calculated.
- `volunteers.csv` is updated.
- All volunteer data is outputed.
##### Example Output:
```text
   name  bags_counted  bags_correct  percentage_correct
0  Alex             4             3                75.0
1   Sam             2             2               100.0
```
#### 4. Exit
- Data being stored permanently requires the program to be exited this way
- Exits the recursive loop
## Running the Program
### Requirements
#### Languages and modules
- Python 3
- pandas

Install the required library using:

```bash
pip install -r requirements.txt
```

Run the program from the project folder using:

```bash
python main.py
```

#### CSV Files
The program needs these three CSV files in the same folder as `main.py`. File names and column headings must match exactly. These can also been downloaded from the `documents` folder and moved to the same folder as `main.py`.

**`totals.csv`** needs a starting row of zeros:
```csv
total_bags,total_money
0,0
```
**`volunteer data.csv`** only needs the headings to begin with:
```csv
name,bags_counted,bags_correct,percentage_correct
```
**`coin count.csv`** only needs the headings to begin with:
```csv
bag type,value,volunteer
```
## Technologies Used
- Python
- pandas
- CSV files for data storage
## What I Learned and Developed
- Learned how to use pandas to read, update and save CSV files.
- Used dictionaries to store coin weights and bag values.
- Validated user input using loops.
- Organised my code into functions.
- Saved data so that it carries over between sessions.
## Improvements or things I could change
- Implement a GUI.
- Store data with SQLLite
- Use iteration instead of repeatedly calling the main loop.
