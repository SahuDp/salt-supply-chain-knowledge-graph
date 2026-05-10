print("\n===================================")
print(" GLOBAL SUPPLY CHAIN RISK ANALYSIS ")
print("===================================\n")

# Supply chain risk dataset
risks = [

    {
        "Risk": "Port Closure",
        "Impact": "Shipment Delays",
        "Severity": "High"
    },

    {
        "Risk": "Fuel Price Increase",
        "Impact": "Transportation Cost Increase",
        "Severity": "Medium"
    },

    {
        "Risk": "Inventory Shortage",
        "Impact": "Warehouse Supply Failure",
        "Severity": "High"
    },

    {
        "Risk": "Bad Weather",
        "Impact": "Global Shipping Delays",
        "Severity": "Medium"
    },

    {
        "Risk": "Labor Strike",
        "Impact": "Port Operations Stopped",
        "Severity": "High"
    },

    {
        "Risk": "Container Shortage",
        "Impact": "Export Delays",
        "Severity": "Medium"
    }
]

# Display risk analysis
for index, risk in enumerate(risks, start=1):

    print(f"Risk {index}")

    print(
        f"Risk Name : {risk['Risk']}"
    )

    print(
        f"Impact    : {risk['Impact']}"
    )

    print(
        f"Severity  : {risk['Severity']}"
    )

    print("-----------------------------------")

print("\n===================================")
print(" RISK ANALYSIS COMPLETED ")
print("===================================\n")