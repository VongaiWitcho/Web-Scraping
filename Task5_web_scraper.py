import tkinter as tk
from tkinter import messagebox
import requests
from bs4 import BeautifulSoup
import csv

def scrape_website():
    url = entry_url.get().strip()

    if not url:
        messagebox.showerror("Error", "Please enter a website URL")
        return

    try:
        response = requests.get(url, timeout=10)
        response.raise_for_status()
        soup = BeautifulSoup(response.text, "html.parser")

        products = soup.find_all("article")

        if not products:
            messagebox.showerror(
                "Error",
                "No product data found.\nThis site may not be supported."
            )
            return

        with open("scraped_data.csv", "w", newline="", encoding="utf-8") as file:
            writer = csv.writer(file)
            writer.writerow(["Title", "Price", "Rating"])

            for item in products:
                title = item.find("h3")
                price = item.find("p", class_="price_color")
                rating = item.find("p", class_="star-rating")

                writer.writerow([
                    title.text.strip() if title else "N/A",
                    price.text.strip() if price else "N/A",
                    rating["class"][1] if rating else "N/A"
                ])

        messagebox.showinfo(
            "Success",
            f"Data successfully scraped from:\n{url}\n\nSaved as scraped_data.csv"
        )

    except requests.exceptions.RequestException as e:
        messagebox.showerror("Error", f"Request failed:\n{e}")

# ---------------- GUI ---------------- #

app = tk.Tk()
app.title("Web Scraper")
app.geometry("420x200")

tk.Label(
    app,
    text="Enter Website URL to Scrape",
    font=("Arial", 11)
).pack(pady=10)

entry_url = tk.Entry(app, width=55)
entry_url.pack(pady=5)

# Example URL shown
entry_url.insert(0, "http://books.toscrape.com/")

tk.Button(
    app,
    text="Scrape Website",
    command=scrape_website,
    width=20
).pack(pady=15)

app.mainloop()
