# Simple-Market-Making-Simulator
This is an educational Python simulation of a simple market maker, exploring bid–ask quotes, order execution, and inventory-skewed pricing.

#Overview

This project simulates a market maker that posts bid and ask prices,
interacts with customer limit orders, and tracks cash and inventory.
It also compares fixed quotes with inventory-skewed quotes.

#How it works

The simulator processes orders a round at a time. It then checks if the conditions are met to execute a customer order. Using inventory skew the market maker adjusts its bid and ask quotes relative to the reference price, based on its current inventory. After the order it updates the cash and inventory and calculates its wealth.

#Software
- Python
- Matplotlib

#Conclusion

This project uses a simplified model of market making for learning purposes and does not capture all the complexities of real financial markets. It could be extended with more realistic order flow, additional market-making features, and tests across a wider range of scenarios.
