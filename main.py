import csv
import datetime
import json
import os


def prompt_date():
    month = int(input("""Enter the month as MM
->"""))

    day = int(input("""Enter the day as DD
->"""))

    year = int(input("""Enter the year as YYYY
->"""))

    return datetime.date(year, month, day)


def prompt_mood():
    available_moods = f"Enter the mood you'd like:\n"
    # Read moods.csv file
    mood_value = None
    with open('resources/moods.csv', "r") as file:
        moods_file = csv.reader(file)
        for line in moods_file:
            for value in range(len(line)):
                available_moods += f"{value + 1}. {line[value]}\n"
        available_moods += "->"
        mood_value = int(input(available_moods)) - 1
    return line[mood_value]


def log_mood():
    # Prompt for the date
    date = prompt_date()

    # Prompt for the mood
    mood = prompt_mood()

    # Prompt for the note
    note = input(f"Enter a note for today's {mood} mood:\n")

    # Logging mood to the logs.json file
    # Create a single log object as such:
    # {
    #   "date": "...",
    #   "mood": "...",
    #   "note": "..."
    # }
    log = {
        "date": json.dumps(date.isoformat()),
        "mood": mood,
        "note": note
    }

    # Append the log object to logs.json
    if os.path.isfile("output/logs.json"):
        with open("output/logs.json", "r+") as file:
            data = json.load(file)

            data["logs"].append(log)

            file.seek(0)
            json.dump(data, file, indent=4)
    else:
        with open("output/logs.json", "w") as file:
            logs = {
                "logs": [
                    log
                ]
            }
            json.dump(logs, file, indent=4)


def view_by_mood():
    if not os.path.isfile("output/logs.json"):
        print("There are not logs yet?!\nEnter your first log to view by mood.")
    else:
        mood = prompt_mood()
        with open("output/logs.json") as file:
            data = json.load(file)
            # Read each log in logs to display the logs that match the mood
            for log in data["logs"]:
                if log["mood"] == mood:
                    print(
                        f"Mood: {log['mood']}\nDate: {log['date']}\nNote: {log['note']}\n"
                    )


def view_by_date():
    if not os.path.isfile("output/logs.json"):
        print("There are not logs yet?!\nEnter your first log to view by date.")
    else:
        date = prompt_date()
        with open("output/logs.json") as file:
            data = json.load(file)
            # Read each log in logs to display the logs that match the date
            for log in data["logs"]:
                if log["date"] == json.dumps(date.isoformat()):
                    print(
                        f"Date: {log['date']}\nMood: {log['mood']}\nNote: {log['note']}\n"
                    )


##################
# Assumption: short term is defined as a mood that is held for <= 3 days
# short_term_insight() will display the moods that are held for at most 3 consecutive days or less
def short_term_insight():
    counter = 0
    short_term_counter = dict()

    with open("output/logs.json") as file:
        data = json.load(file)

        prev_mood = data["logs"][0]["mood"]
        for log in data["logs"]:
            if prev_mood == log["mood"]:
                counter += 1
            else:
                if counter >= 1 and counter <= 3:
                    short_term_counter.update(
                        {prev_mood: short_term_counter.get(prev_mood, 0) + 1}
                    )
                counter = 1
                prev_mood = log["mood"]
        if counter >= 1 and counter <= 3:
            short_term_counter.update(
                {prev_mood: short_term_counter.get(prev_mood, 0) + 1}
            )
    print(f"Frequency of short term moods\n{short_term_counter}")
    print(f"Short term moods: {sum(short_term_counter.values())}")


##################
# Assumption: long term is defined as a mood that is held for >= 4 days
# long_term_insight() will display the moods that are held for at least 4 or more days
def long_term_insight():
    counter = 0
    long_term_counter = dict()

    with open("output/logs.json") as file:
        data = json.load(file)

        prev_mood = data["logs"][0]["mood"]
        for log in data["logs"]:
            if prev_mood == log["mood"]:
                counter += 1
            else:
                if counter >= 4:
                    long_term_counter.update(
                        {prev_mood: long_term_counter.get(prev_mood, 0) + 1}
                    )
                counter = 1
                prev_mood = log["mood"]
        if counter >= 4:
            long_term_counter.update(
                {prev_mood: long_term_counter.get(prev_mood, 0) + 1}
            )

    print(f"Frequency of long term moods\n{long_term_counter}")
    print(f"Long term moods: {sum(long_term_counter.values())}")


##################
# Assumption: Mood swings are changes in mood regardless of however long the state of the mood is
# mood_swing_insight() will display the number of mood swings
def mood_swing_insight():
    mood_swings = 1  # It starts with the first mood being set

    with open("output/logs.json") as file:
        data = json.load(file)

        prev_mood = None
        for log in data["logs"]:
            if prev_mood != log["mood"]:
                mood_swings += 1
                prev_mood = log["mood"]
    print(f"Frequency of mood swings: {mood_swings}")


def main():
    print(
        """Welcome to Mood Tracker!
Log your daily mood to get insight on your short-term and long-term moods and mood swings."""
    )

    task_num = int(input(
        """Enter a number from below to execute that function
0. Exit
1. Log a mood
2. View by date
3. View by mood
4. Short-term insight
5. Long-term insight
6. Mood swing insight
-> """
    ))
    while task_num != 0:
        if task_num == 1:
            log_mood()
        elif task_num == 2:
            view_by_date()
        elif task_num == 3:
            view_by_mood()
        elif task_num == 4:
            short_term_insight()
        elif task_num == 5:
            long_term_insight()
        elif task_num == 6:
            mood_swing_insight()
        task_num = int(input(
            """Enter a number from below to execute that function
0. Exit
1. Log a mood
2. View by date
3. View by mood
4. Short-term insight
5. Long-term insight
6. Mood swing insight
-> """
        ))


if __name__ == "__main__":
    main()
