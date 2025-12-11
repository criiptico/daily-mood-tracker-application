# Daily Mood Tracker Application

A Python CLI application that achieves the following objective:
_"Create an application to record and track mood.
Let user log their daily mood as happy, sad, anxious, etc. The user should also be able
to provide a date and a note.
The application should allow users to view the mood log by date and mood type,
providing insight into the short-term and long-term state of their mood and mood
swings."_

## Design Approach

I initially wanted to attempt using different design patterns into the program. I started looking at creational and behavioral design patterns like the factory and template design patterns. Though I later discovered that I was overcomplicating a project that didn't need to be overengineered. It's important to remember to deliver just as the client asked to the best of your ability.

I decided to approach this like I would in my Programming Languages class (CS 341).

I decided to go with a simple interface with a main loop that can execute some functions associated with numbers.

After that I thought of how I wanted to store my data. Since I've used TSV, CSV, and JSON before, I decided to use JSON. JSON lets me store related data and lets me easily sift through it. I used a CSV for storing, adding, and removing moods since it's irrelevant with the program's code. Moods don't have a direct impact to the program, but they do with the user. Creating a database for a simple program like this seemed like overkill. If it's not required, then it's best to do this as simple as possible.

I then decided to start creating each function. The easiest functions to create were `log_mood()`, `view_by_date()`, and`view_by_mood()`. These functions were self explanatory. The functions I struggled with a bit more were `short_term_insight()`, `long_term_insight()`, and `mood_swing_insight()`.

Since I wasn't sure how to define each of these **insights**, I decided to make assumptions.

- Assumption: short term is defined as a mood that is held for <= 3 days
- Assumption: long term is defined as a mood that is held for >= 4 days
- Assumption: Mood swings are changes in mood regardless of however long the state of the mood is

After that, I was able to create `mood_swing_insight()` relatively quickly. The onese I struggled with a bit more were `short_term_insight()` and `long_term_insight()` since I was making sure I had covered the edge cases.

Finally, after completing it, I decided to check if there's any other ways to modularize the code, but it looks like it's as concise as I could make it.

## Key files and folders

### Files

Some of the key files in the program are the creation of `logs.json` and `moods.csv`.

`logs.json` is where the user's logs were stored. To get some more logs so that I could use for testing, I used Claude.ai to generate 70 logs.

`moods.csv` is where the user can put different moods they learn about and want to use in the program. It's easiest to handle moods this way because it doesn't interfere with the code. The only person this matters to is the user.

### Folders

I created two folders for this project:

- `output`
- `resources`

`output` is used to generate the `logs.json` file and to keep track of the user's logs.

`resources` is used to keep track of resources that are necessary for the program to work as intended. If there are no resources, there is no program.

## Run, test, and verify

### Run

To run the program, simply get to the root folder `mood-tracker` and run `python main.py` in the command line. Then follow the prompts.

### Test

To test the program, edit the `logs.json` file and `moods.csv` file. You can append a new log to `logs.json` through the program, but you can only delete them by interacting with the file itself. To edit the `moods.csv` file, you need to edit the file itself.

### Verify

To verify the program, I used Claude.ai to verify that my outputs for short-term and long-term insights against the `logs.json` file Claude.ai generated were the same. There is no other way to verify the program.

### Data

Data is already included. Feel free to generate some more!
