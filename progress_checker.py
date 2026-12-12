# NOTE: graphics.py (John Zelle's graphics library) must be saved in the same
# folder as this file so that the import below works.
from graphics import GraphWin, GraphicsError, Rectangle, Text, Line, Point, color_rgb

# ---------------------------------------------------------------------------
# Constants
# ---------------------------------------------------------------------------
VALID_CREDITS = [0, 20, 40, 60, 80, 100, 120]
TOTAL_CREDITS = 120
OUTPUT_FILE_NAME = "progression_data.txt"

OUTCOME_PROGRESS = "Progress"
OUTCOME_TRAILER = "Progress (module trailer)"
OUTCOME_RETRIEVER = "Module retriever"
OUTCOME_EXCLUDE = "Exclude"


def read_credit(prompt_text):
    """Keep asking until the user enters an integer that is an allowed credit value."""
    while True:
        user_input = input(prompt_text)

        try:
            credit = int(user_input)
        except ValueError:
            print("Integer required")
            continue

        if credit not in VALID_CREDITS:
            print("Out of range")
            continue

        return credit


def read_valid_credits():
    """Read pass, defer and fail credits. Ask again for all three if the total is not 120."""
    while True:
        pass_credits = read_credit("Enter your total PASS credits: ")
        defer_credits = read_credit("Enter your total DEFER credits: ")
        fail_credits = read_credit("Enter your total FAIL credits: ")

        if pass_credits + defer_credits + fail_credits == TOTAL_CREDITS:
            return pass_credits, defer_credits, fail_credits

        print("Total incorrect")


def get_progression_outcome(pass_credits, fail_credits):
    """
    Work out the progression outcome from Table 1 using only four conditions.
    Defer credits are not needed because the total is always 120:
      - 120 pass                -> Progress
      - 100 pass                -> Progress (module trailer)
      - otherwise, 80+ fail     -> Exclude
      - everything else         -> Module retriever
    """
    if pass_credits == 120:
        return OUTCOME_PROGRESS
    elif pass_credits == 100:
        return OUTCOME_TRAILER
    elif fail_credits >= 80:
        return OUTCOME_EXCLUDE
    else:
        return OUTCOME_RETRIEVER


def ask_to_continue():
    """Return True if the staff member enters 'y', False if they enter 'q'."""
    print("Would you like to enter another set of data?")
    while True:
        choice = input("Enter 'y' for yes or 'q' to quit and view results: ").strip().lower()
        if choice == "y":
            return True
        if choice == "q":
            return False
        print("Please enter 'y' or 'q'.")


def draw_histogram(outcome_counts):
    """Draw a bar chart of the outcome counts and return the window so it can be closed later."""
    window_width = 600
    window_height = 500
    baseline_y = 400          # y position of the bottom of the bars
    tallest_bar_height = 250  # height of the bar with the highest count
    bar_width = 105
    gap_between_bars = 12

    # (label under bar, outcome key, fill colour)
    categories = [
        ("Progress", OUTCOME_PROGRESS, color_rgb(170, 250, 160)),
        ("Trailer", OUTCOME_TRAILER, color_rgb(160, 200, 140)),
        ("Retriever", OUTCOME_RETRIEVER, color_rgb(170, 190, 115)),
        ("Excluded", OUTCOME_EXCLUDE, color_rgb(210, 175, 175)),
    ]

    total_students = sum(outcome_counts.values())
    highest_count = max(outcome_counts.values())

    window = GraphWin("Histogram", window_width, window_height)
    window.setBackground(color_rgb(237, 241, 237))

    title = Text(Point(window_width / 2, 40), "Histogram Results")
    title.setSize(20)
    title.setStyle("bold")
    title.setTextColor(color_rgb(100, 100, 100))
    title.draw(window)

    all_bars_width = len(categories) * bar_width + (len(categories) - 1) * gap_between_bars
    start_x = (window_width - all_bars_width) / 2

    for position, (label, outcome_key, bar_colour) in enumerate(categories):
        count = outcome_counts[outcome_key]

        # Scale the bar so the highest count always fits; avoid dividing by zero.
        if highest_count > 0:
            bar_height = (count / highest_count) * tallest_bar_height
        else:
            bar_height = 0

        left_x = start_x + position * (bar_width + gap_between_bars)
        right_x = left_x + bar_width
        top_y = baseline_y - bar_height
        centre_x = left_x + bar_width / 2

        bar = Rectangle(Point(left_x, top_y), Point(right_x, baseline_y))
        bar.setFill(bar_colour)
        bar.setOutline(color_rgb(110, 110, 110))
        bar.draw(window)

        count_text = Text(Point(centre_x, top_y - 15), str(count))
        count_text.setSize(16)
        count_text.setStyle("bold")
        count_text.setTextColor(color_rgb(110, 125, 150))
        count_text.draw(window)

        label_text = Text(Point(centre_x, baseline_y + 20), label)
        label_text.setSize(14)
        label_text.setStyle("bold")
        label_text.setTextColor(color_rgb(110, 125, 150))
        label_text.draw(window)

    baseline = Line(Point(start_x - 25, baseline_y), Point(start_x + all_bars_width + 25, baseline_y))
    baseline.setOutline(color_rgb(110, 110, 110))
    baseline.draw(window)

    total_text = Text(Point(window_width / 2, baseline_y + 55), str(total_students) + " outcomes in total.")
    total_text.setSize(16)
    total_text.setStyle("bold")
    total_text.setTextColor(color_rgb(110, 125, 150))
    total_text.draw(window)

    return window


def print_outcome_totals(outcome_counts):
    """Print the number of students in each category and the overall total."""
    print()
    print("Progress:", outcome_counts[OUTCOME_PROGRESS])
    print("Trailer:", outcome_counts[OUTCOME_TRAILER])
    print("Retriever:", outcome_counts[OUTCOME_RETRIEVER])
    print("Excluded:", outcome_counts[OUTCOME_EXCLUDE])
    print(sum(outcome_counts.values()), "outcomes in total.")


def format_record(outcome, pass_credits, defer_credits, fail_credits):
    """Build one output line, e.g. 'Progress (module trailer) - 100, 0, 20'."""
    return f"{outcome} - {pass_credits}, {defer_credits}, {fail_credits}"


def print_records_from_list(progression_records):
    """Print every stored record (a nested list) in the required format."""
    print()
    print("Part 2:")
    for outcome, pass_credits, defer_credits, fail_credits in progression_records:
        print(format_record(outcome, pass_credits, defer_credits, fail_credits))


def clear_text_file():
    """Empty the text file at the start so each run only contains its own data."""
    try:
        with open(OUTPUT_FILE_NAME, "w", encoding="utf-8"):
            pass
    except OSError:
        print("Warning: could not prepare the file", OUTPUT_FILE_NAME)


def save_record_to_text_file(outcome, pass_credits, defer_credits, fail_credits):
    """Append one record to the text file."""
    try:
        with open(OUTPUT_FILE_NAME, "a", encoding="utf-8") as output_file:
            output_file.write(format_record(outcome, pass_credits, defer_credits, fail_credits) + "\n")
    except OSError:
        print("Warning: could not save data to", OUTPUT_FILE_NAME)


def print_records_from_text_file():
    """Read the text file back and print each stored line."""
    print()
    print("Part 3:")
    try:
        with open(OUTPUT_FILE_NAME, "r", encoding="utf-8") as input_file:
            for line in input_file:
                print(line.strip())
    except OSError:
        print("Warning: could not read data from", OUTPUT_FILE_NAME)


def main():
    progression_records = []  # Part 2: nested list [outcome, pass, defer, fail]
    outcome_counts = {
        OUTCOME_PROGRESS: 0,
        OUTCOME_TRAILER: 0,
        OUTCOME_RETRIEVER: 0,
        OUTCOME_EXCLUDE: 0,
    }

    clear_text_file()

    keep_entering_data = True
    while keep_entering_data:
        pass_credits, defer_credits, fail_credits = read_valid_credits()
        outcome = get_progression_outcome(pass_credits, fail_credits)
        print(outcome)

        outcome_counts[outcome] += 1
        progression_records.append([outcome, pass_credits, defer_credits, fail_credits])
        save_record_to_text_file(outcome, pass_credits, defer_credits, fail_credits)

        keep_entering_data = ask_to_continue()

    # 'q' was entered: show the histogram, then Part 2 and Part 3 output.
    print_outcome_totals(outcome_counts)
    histogram_window = draw_histogram(outcome_counts)
    print_records_from_list(progression_records)
    print_records_from_text_file()

    print()
    print("Click inside the histogram window to close it.")
    try:
        histogram_window.getMouse()
        histogram_window.close()
    except GraphicsError:
        pass  # the window was already closed by the user


if __name__ == "__main__":
    main()