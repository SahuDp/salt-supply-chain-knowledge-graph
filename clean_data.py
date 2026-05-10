import pandas as pd

print("\n===================================")
print(" STARTING DATA CLEANING PROCESS ")
print("===================================\n")

try:

    # Load dataset
    df = pd.read_csv(
        './data/DataCoSupplyChainDataset.csv',
        encoding='latin-1'
    )

    print("Dataset Loaded Successfully\n")

    # Dataset shape
    print(f"Total Rows    : {df.shape[0]}")
    print(f"Total Columns : {df.shape[1]}\n")

    # Display available columns
    print("AVAILABLE COLUMNS:\n")

    for column in df.columns:
        print(f"- {column}")

    print("\n===================================\n")

    # Select important supply chain columns
    clean_df = df[[

        'Category Name',
        'Customer Country',
        'Department Name',
        'Market',
        'Order City',
        'Order Country',
        'Shipping Mode',
        'Delivery Status'

    ]]

    # Rename columns
    clean_df.columns = [

        'Product_Category',
        'Customer_Country',
        'Distributor',
        'Market',
        'Warehouse_City',
        'Destination_Country',
        'Shipping_Mode',
        'Delivery_Status'

    ]

    # Remove null values
    clean_df = clean_df.dropna()

    # Remove duplicate rows
    clean_df = clean_df.drop_duplicates()

    # Take sample rows
    clean_df = clean_df.head(100)

    # Save cleaned dataset
    clean_df.to_csv(
        './data/clean_supply_chain.csv',
        index=False
    )

    print("CLEANED DATASET PREVIEW:\n")

    print(clean_df.head())

    print("\n===================================")

    print(f"Final Clean Rows : {clean_df.shape[0]}")

    print(f"Final Columns    : {clean_df.shape[1]}")

    print("===================================\n")

    print("Cleaned Dataset Saved Successfully")

    print(
        "\nFile Location : ./data/clean_supply_chain.csv"
    )

    print("\n===================================")
    print(" DATA CLEANING COMPLETED ")
    print("===================================\n")

except FileNotFoundError:

    print("\nERROR: Dataset file not found.")
    print(
        "Make sure DataCoSupplyChainDataset.csv exists inside data folder.\n"
    )

except KeyError as e:

    print("\nERROR: Column not found.\n")

    print(e)

except Exception as e:

    print("\nUNEXPECTED ERROR OCCURRED:\n")

    print(e)