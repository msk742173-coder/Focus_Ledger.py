import csv
from pathlib import Path

LOG = Path("session.csv")

def add_session():
  task = input("What did you work on?").strip()
  if not task:
    print("Enter a task name.")
    return
  try:
    minutes = int(input("Minutes spent:"))
    if minutes <= 0:
      raise ValueError
  except valueError:
    print("Enter a positive whole number.")
    return
  with LOG.open("a", newline="", encoding= "uft-8")as file:
    csv.writer(file).writerow([task,minutes])
  print("Session Saved.")

def show_summary():
  if not LOG.exist():
    print("No session yet.")
    return
  totals = {}
  with LOG.open(newline="", encoding="utf-8") as file:
    for task, minutes in sorted(totals.intems(), key = lambda item: item[1], reverse = True):
      print(f"Total: {sum(totals.values())}min")
  while True:
    print("\n1. Log a session\n2. View summary\n3. Exit")
    choice = input("Choose:").strip()
    if choice == "1":
      add_session()
    elif choice == "2":
      show_summary()
    elif choice == "3":
      break
    else:
      print("Choose 1, 2, or 3.")
