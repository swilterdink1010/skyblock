# Version Log

## 2026-11-30 | v0.0.1

> Initial beta release

Barebones tool release with 4 different tool tabs, API profile data fetching, and manual upgrade entry.

  - Best Value Upgrades tab
    - Given the current composter upgrades entered, displays the best value upgrades (ordered by profit/hr gain), the cost to purchase each upgrade, and a list of materials required for the upgrade.

        - Includes a toggle to show non-profitable upgrades.

  - Compost Rates tab
    - Given the current composter upgrades entered, displays a multitude of statistics that describe the state of the composter.
        - Fuel cap
        - Organic matter cap
        - Runtime
        - Average compost per hr
        - Profit per hour
        - Profit per refill

    - Displays the current sell price of compost, with a toggle to switch between instant sell and sell offers

    - Includes a section to pick the organic matter source and fuel source used for calculations, along with how many items are needed to refill without wasting organic matter/fuel and how much purchasing that amount of items would cost. Also includes a toggle to switch between instant buy and buy orders.

  - Target Uptime tab
    - Given the target uptime goal and the current composter upgrades entered, shows the most efficient upgrades for the composter to be able to run for the target uptime without refilling.

    - Shows the cost to purchase the suggested upgrades and the materials required for the suggested upgrades.

  - Bottom Line Upgrades tab
    - Given the bottom line goal and the current composter upgrades entered, shows the most efficient upgrades for the composter to generate the bottom line in profit.
        - Includes buy/sell mode options and a toggle between target profit per hour and profit per refill.

    - Shows the cost to purchase the suggested upgrades and the materials required for the suggested upgrades.

## 2026-12-2026 | v0.0.2 - Active

- Added all matter and fuel sources to the tool.
  - Matter and fuel sources are dynamically sorted by cost per hour.