from selenium import webdriver
from selenium.webdriver.edge.service import Service
from selenium.webdriver.common.by import By
from webdriver_manager.microsoft import EdgeChromiumDriverManager
import csv


# Scrape all laptops from every available page
def scrape_laptops():
    print("\nLoading laptop listings...")

    driver = webdriver.Edge(service=Service(EdgeChromiumDriverManager().install()))
    laptops = []
    page = 1

    while True:
        url = f"https://webscraper.io/test-sites/e-commerce/static/computers/laptops?page={page}"
        driver.get(url)

        names = driver.find_elements(By.CLASS_NAME, "title")
        prices = driver.find_elements(By.CLASS_NAME, "price")

        if len(names) == 0:
            break

        print(f"Page {page}: found {len(names)} laptops")

        for name, price in zip(names, prices):
            laptops.append({
                "name": name.text.strip(),
                "price": float(price.text.replace("$", ""))
            })

        page += 1

    driver.quit()

    if len(laptops) == 0:
        print("Warning: no laptops were scraped.")
    else:
        print(f"\nLoaded {len(laptops)} laptops.\n")

    return laptops


# Filter the laptops based on budget and keyword
def filter_laptops(laptops, max_price, keyword):
    results = []

    for laptop in laptops:
        if laptop["price"] <= max_price and (
            keyword == "" or keyword.lower() in laptop["name"].lower()
        ):
            results.append(laptop)

    return results


# Sort the search results
def sort_laptops(laptops, choice):
    if choice == "1":
        laptops.sort(key=lambda laptop: laptop["name"].lower())

    elif choice == "2":
        laptops.sort(key=lambda laptop: laptop["price"])

    elif choice == "3":
        laptops.sort(key=lambda laptop: laptop["price"], reverse=True)

    return laptops


# Display the results
def display_laptops(laptops):
    if len(laptops) == 0:
        print("\nNo matching laptops found.\n")
        return

    print("\nSearch Results")
    print("=" * 80)

    for i, laptop in enumerate(laptops, start=1):
        print(f"{i}. {laptop['name']}")
        print(f"   Price: ${laptop['price']:.2f}")
        print("-" * 80)

    print(f"\nFound {len(laptops)} matching laptops.\n")


# Save results to a CSV file
def save_results(laptops):
    if len(laptops) == 0:
        print("Nothing to save.")
        return

    try:
        with open("laptop_results.csv", "w", newline="", encoding="utf-8") as file:
            writer = csv.writer(file)

            writer.writerow(["Laptop", "Price"])

            for laptop in laptops:
                writer.writerow([laptop["name"], laptop["price"]])

        print("\nResults saved to laptop_results.csv\n")

    except PermissionError:
        print("\nUnable to save. Close laptop_results.csv and try again.\n")


# Keep asking until the user enters a valid budget
def get_budget():
    while True:
        try:
            budget = float(input("Enter your maximum budget: $"))

            if budget < 0:
                print("Budget cannot be negative.")
                continue

            return budget

        except ValueError:
            print("Please enter a valid number.")


# Get a valid sorting choice
def get_sort_choice():
    print("\nSort Options")
    print("1. Alphabetical")
    print("2. Lowest Price")
    print("3. Highest Price")

    while True:
        choice = input("Choose an option: ")

        if choice in ["1", "2", "3"]:
            return choice

        print("Please enter 1, 2, or 3.")


# Run a single search
def run_query(laptops):
    max_price = get_budget()

    keyword = input(
        "Keyword (ThinkPad, Aspire, Pavilion, Inspiron, Latitude, EliteBook, etc.): "
    ).strip()

    choice = get_sort_choice()

    results = filter_laptops(laptops, max_price, keyword)
    results = sort_laptops(results, choice)

    display_laptops(results)

    save = input("Save results to CSV? (y/n): ").strip().lower()

    if save == "y":
        save_results(results)


# Main program
def main():
    laptops = scrape_laptops()

    if len(laptops) == 0:
        print("No laptop data could be loaded. Program ending.")
        return

    while True:
        run_query(laptops)

        again = input("\nRun another search? (y/n): ").strip().lower()

        if again != "y":
            print("End.")
            break


if __name__ == "__main__":
    main()
