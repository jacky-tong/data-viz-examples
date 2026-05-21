#!/usr/bin/env python3
"""
Viz Toolkit — A collection of data visualization examples.

Generate various charts from the command line.
Supports displaying on screen or saving to PNG files.

Usage:
    python viz_toolkit.py                    # show all charts
    python viz_toolkit.py --chart study      # show one chart
    python viz_toolkit.py --chart all --save # save all to output/
    python viz_toolkit.py --list             # list available charts
"""

import argparse
import os
import matplotlib.pyplot as plt


def _setup_figure(title, xlabel, ylabel):
    plt.figure(figsize=(8, 5))
    plt.title(title, fontsize=14, fontweight="bold")
    plt.xlabel(xlabel, fontsize=11)
    plt.ylabel(ylabel, fontsize=11)
    plt.grid(True, alpha=0.3)


def _finish_chart(name, save):
    plt.tight_layout()
    if save:
        os.makedirs("output", exist_ok=True)
        path = f"output/{name}.png"
        plt.savefig(path, dpi=150, bbox_inches="tight")
        print(f"  -> Saved: {path}")
    else:
        plt.show()
    plt.close()


def study_hours(save=False):
    """Weekly study hours tracked across 7 days."""
    _setup_figure("Weekly Study Hours Tracker", "Day of Week", "Hours Studied")
    days = [1, 2, 3, 4, 5, 6, 7]
    hours = [3, 4, 5, 6, 4, 2, 7]
    plt.plot(days, hours, marker="o", linewidth=2, linestyle="--",
             color="#2E86AB", label="Study Hours")
    plt.xticks(days, ["Mon", "Tue", "Wed", "Thu", "Fri", "Sat", "Sun"])
    plt.legend()
    plt.ylim(0, max(hours) + 2)
    _finish_chart("study_hours", save)


def student_marks(save=False):
    """Compare marks of two students across 4 subjects."""
    _setup_figure("Student Marks Comparison", "Subject", "Marks")
    subjects = [1, 2, 3, 4]
    student_a = [85, 90, 75, 80]
    student_b = [78, 88, 82, 85]
    plt.plot(subjects, student_a, "o--", color="#A23B72", linewidth=2,
             label="Student A")
    plt.plot(subjects, student_b, "o--", color="#3B8EA5", linewidth=2,
             label="Student B")
    plt.xticks(subjects, ["Math", "Science", "English", "CS"])
    plt.legend()
    plt.ylim(0, 100)
    _finish_chart("student_marks", save)


def monthly_sales(save=False):
    """Track monthly sales across the first 4 months."""
    _setup_figure("Monthly Sales Tracker", "Month", "Sales (USD)")
    months = [1, 2, 3, 4]
    sales = [150, 200, 250, 300]
    plt.plot(months, sales, "o--", color="#F18F01", linewidth=2,
             label="2025 Sales")
    plt.xticks(months, ["Jan", "Feb", "Mar", "Apr"])
    plt.legend()
    plt.ylim(0, max(sales) + 50)
    _finish_chart("monthly_sales", save)


def electricity_bill(save=False):
    """Track electricity bills over 6 months."""
    _setup_figure("Electricity Bill Over 6 Months", "Month", "Bill (USD)")
    months = list(range(1, 7))
    bills = [3500, 4000, 3900, 4300, 4200, 4050]
    labels = ["Jan", "Feb", "Mar", "Apr", "May", "Jun"]
    plt.plot(months, bills, "o--", color="#C73E1D", linewidth=2,
             label="Monthly Bill")
    plt.xticks(months, labels)
    plt.legend()
    plt.ylim(0, max(bills) + 500)
    _finish_chart("electricity_bill", save)


def covid_cases(save=False):
    """Track COVID-19 cases over 5 weeks."""
    _setup_figure("COVID-19 Case Tracker", "Week", "Number of Cases")
    weeks = [1, 2, 3, 4, 5]
    cases = [100, 200, 400, 300, 150]
    plt.fill_between(weeks, cases, alpha=0.2, color="#2E86AB")
    plt.plot(weeks, cases, marker="o", linewidth=2, linestyle="--",
             color="#2E86AB", label="Weekly Cases")
    plt.xticks(weeks, ["W1", "W2", "W3", "W4", "W5"])
    plt.legend()
    plt.ylim(0, max(cases) + 100)
    _finish_chart("covid_cases", save)


def main():
    parser = argparse.ArgumentParser(
        description="Viz Toolkit — data visualization examples powered by Matplotlib"
    )
    parser.add_argument(
        "--chart", default="all",
        choices=["all", "study", "marks", "sales", "bill", "covid"],
        help="Which chart to generate (default: all)",
    )
    parser.add_argument(
        "--save", action="store_true",
        help="Save charts to output/ directory instead of displaying on screen",
    )
    parser.add_argument(
        "--list", action="store_true",
        help="List available charts and exit",
    )
    args = parser.parse_args()

    charts = {
        "study": ("Weekly Study Hours", study_hours),
        "marks": ("Student Marks Comparison", student_marks),
        "sales": ("Monthly Sales", monthly_sales),
        "bill":  ("Electricity Bill", electricity_bill),
        "covid": ("COVID-19 Cases", covid_cases),
    }

    if args.list:
        print("Available charts:\n")
        for name, (desc, _) in charts.items():
            print(f"  {name:<10s}  {desc}")
        print("\nUse: python viz_toolkit.py --chart <name> [--save]")
        return

    selected = charts.keys() if args.chart == "all" else [args.chart]
    for name in selected:
        desc, func = charts[name]
        print(f"[{name}] Generating: {desc}")
        func(save=args.save)

    mode = "saved to output/" if args.save else "displayed on screen"
    print(f"\nDone. {len(selected)} chart(s) {mode}.")


if __name__ == "__main__":
    main()
