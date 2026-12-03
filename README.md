# 📊 Monthly Expenses

A small, fast tracker for everything you pay each month, split into **house** costs (mortgage, utilities, insurance, taxes), **personal** costs (phone, memberships and the rest) and **investments** (529 plans, retirement and other savings). It shows where the money goes, and makes it easy to compare months, sort, and spot changes.

**Live site:** https://niharkarra.github.io/monthly-expenses/

![Monthly Expenses, light theme](docs/screenshot-light.jpg)

![The month-by-month comparison table](docs/screenshot-table.jpg)

<details>
<summary>Dark theme</summary>

![Monthly Expenses, dark theme](docs/screenshot-dark.jpg)

</details>

## What it does

- **A plain-language summary** at the top says what you spent this month, how it compares with last month, the split between house, personal and investments, and the biggest category. Quick links jump to each section.
- **House, personal and investments** – every category belongs to one of three sections. Switch the whole page between **All**, **House**, **Personal** and **Investments**, and see each section's total and share at a glance.
- **Month picker and range** – step through months, and show the last 3, 6, 12 or 24 months, the year to date, or everything.
- **Summary cards** – the month's total with the change from last month, the split between house, personal and investments, the average per month, the total for the months shown, and the biggest category.
- **Stacked bar chart** – one bar per month, stacked by category or by section. Hover for the breakdown, click a bar to jump to that month.
- **Breakdown** – a donut and list for the selected month, with a ▲/▼ for each category against the month before.
- **Month-wise comparison table** – a House, a Personal and an Investments section, each with a subtotal row and its categories, then a grand total. Click any header to sort by a month, the total, the average or the change. Amounts show in whole dollars; tick **Show cents** for exact figures. Darker cells mean a higher amount for that row.
- **Always-visible rows** – categories you expect to fill in later (Internet, Property Tax, Tesla Car Insurance, NTTA TollTag, Costco Membership) keep a row in the comparison table even when empty. Click a blank cell to add an entry for that category and month. Change the list under **Categories** at the bottom of the page.
- **Compare two months** – pick any two months and see every category's change in dollars and percent, biggest first, with a subtotal for each section.
- **Category filter** – open **Filter categories** and tap a category to hide or show it. Every number, chart and table follows the filter.
- **Website links** – an entry or recurring item can carry a link (for example the county tax office). It shows as a small ↗ link in the expenses list and next to the category name in the tables.
- **Expenses list** – search, sort and filter, with a House/Personal tag on each row. Add, edit and delete your own entries.
- **Recurring expenses** – set a name, amount, day of month, start and optional end. Each one is added to every month in its range, and an end date shows as `(expires YYYY-MM-DD)`.
- **Typical monthly costs** – a template of usual amounts you can add to any month in one click.
- **Light and dark themes**, a print-friendly layout, and a layout that works on a phone.

## House, personal or investments

Each category has a type. Built-in defaults:

| House | Personal | Investments |
|---|---|---|
| Rent / Mortgage, Mortgage Principal, Mortgage Interest, Escrow, HOA / Society, Home Warranty, Condo Insurance, Utilities, Electricity, Water, Trash & Sewer, Gas, Internet, Property Tax, Property Tax Appeal, Maintenance & Repairs, Cleaning, Furniture & Decor | Groceries, Insurance, Car Insurance, Phone, Subscriptions, Dining, Transport, Health, Entertainment, AAA Membership, Other | 529 College Savings, Investments, Retirement |

A category that is not in the list counts as personal until you change it. To change any category, open **Categories** at the bottom of the page, or pick the type when you add an expense. Your choices are saved in your browser. To change the built-in defaults for everyone, edit `GROUP_DEFAULTS` near the top of the script in `index.html`.

## How the data works

There are three layers, merged on the page:

| Layer | Where it lives | Who can change it |
|---|---|---|
| Your entries | Your browser (`localStorage`) | You, on the page |
| Published history | [`expenses.json`](expenses.json) | Edit the file in the repo |
| Recurring items | [`recurring.json`](recurring.json) plus rules you add on the page | The file, or the page |

Nothing is sent to a server. Entries you add on the page stay in that browser. Use **Data → Export JSON** to back them up or move them to another device, and **Import JSON** to load them back. If an imported entry has the same `id` as a published one, the page shows it once.

> The repository is public, so anything in `expenses.json` and `recurring.json` is public. Keep names, addresses, account numbers and card details out of them. Files ending in `-import.json` are git-ignored so personal files are not committed by accident.

### `expenses.json`

A list of one-off or historical entries:

```json
[
  {"id": "water-2026-12", "date": "2026-12-11", "category": "Water, Trash & Sewer", "amount": 165.35, "note": "City bill"}
]
```

`id` must be unique, `date` is `YYYY-MM-DD`, `amount` is a number, and `note` is optional. `url` and `link` are optional: `url` is a website address (it must start with `https://`) and `link` is the label shown for it, for example a tax office or a utility's payment page. A new `category` name appears on the page automatically, as personal until you change it.

### `recurring.json`

```json
[
  {"id": "internet", "name": "Internet", "amount": 55.29, "day": 1, "start": "2026-12", "end": ""}
]
```

`day` is 1 to 31 (short months use their last day), `start` and `end` are `YYYY-MM`, and an empty `end` means it never stops. The `name` is the category shown on the page. If a price changes, end the old item and add a new one that starts the next month.

Run `python3 scripts/validate.py` to check both files. The same check runs on every push.

## Run it locally

It is one static page with no build step and no dependencies.

```sh
git clone https://github.com/niharkarra/monthly-expenses.git
cd monthly-expenses
python3 -m http.server 8080 --bind 127.0.0.1
```

Then open http://127.0.0.1:8080. A local server is needed so the page can load `expenses.json` and `recurring.json`. Opening `index.html` directly from disk also works, but without those two files.

## Publish your own copy

1. Fork or copy the repo.
2. Replace the contents of `expenses.json` and `recurring.json` with your own, or empty both to `[]`.
3. In the repo, go to **Settings → Pages**, choose **Deploy from a branch**, and select `main` and `/ (root)`.

To change the starting amounts in **Typical monthly costs**, edit `TPL_DEFAULT` near the top of the script in `index.html`. To add suggested categories, edit the `CATS` list next to it.

## Project layout

```
index.html              the whole app: markup, styles and script
expenses.json           published expense history
recurring.json          published recurring items
scripts/validate.py     checks the two data files
.github/workflows/      runs the check on push and pull request
docs/                   screenshots
```

## Notes

- The page asks search engines not to index it (`noindex`), but it is still reachable by anyone with the link.
- Amounts are in US dollars. To change the currency, edit the `fmt` and `fmt0` helpers in `index.html`.
- Every value that is shown on the page is HTML-escaped, and CSV export neutralizes spreadsheet formulas.
- Browser storage keys still start with `houseExpenses.` so data saved before the rename carries over.
