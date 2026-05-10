# Global Salt Supply Chain Knowledge Graph

This project is a simple supply chain visualization system built using Python and NetworkX.  
The main goal of the project is to understand how salt moves through different stages of the global supply chain, starting from the salt mine to B2B buyers in different markets.

The project also shows how disruptions like port closure, fuel price increase, or inventory shortage can affect the supply chain.

## Project Flow

Khewra Salt Mine  
↓  
Salt Processing Unit  
↓  
Karachi Port  
↓  
Global Maritime Logistics  
↓  
Regional Distribution Hub  
↓  
B2B Buyers

## What This Project Does

- Creates a supply chain knowledge graph
- Shows the movement of salt through logistics stages
- Maps B2B distribution flow
- Visualizes global markets
- Models supply chain risks and breakdowns
- Generates graph visualization using Python

## Supply Chain Risks Included

- Port Closure Risk
- Weather Disruption
- Fuel Price Increase
- Inventory Shortage
- Labor Strike

The graph also shows how one disruption can affect other parts of the supply chain.

Example:

Port Closure Risk  
↓  
Inventory Shortage  
↓  
Food Industry Buyers

## Technologies Used

- Python
- Pandas
- NetworkX
- Matplotlib
- Tkinter

## Dataset

Dataset used: `DataCoSupplyChainDataset.csv`

The dataset contains logistics and supply chain related information such as shipping details, markets, customers, and delivery status.

## Project Structure

```text
SALT_SUPPLY_CHAIN/
│
├── app.py
├── README.md
├── requirements.txt
│
├── data/
│   ├── DataCoSupplyChainDataset.csv
│   └── clean_supply_chain.csv
│
├── scripts/
│   ├── clean_data.py
│   ├── create_knowledge_graph.py
│   └── risk_analysis.py
│
├── screenshots/
│   └── knowledge_graph.png

## How To Run

Activate virtual environment:

  bash
.\venv\Scripts\activate

Install requirements:
 bash
pip install -r requirements.txt

Run project:
  bash
python app.py

## Output

The project generates:

- Knowledge graph visualization
- Supply chain mapping
- B2B distribution flow
- Risk analysis graph

## Conclusion

This project helped in understanding how knowledge graphs can be used in supply chain analysis and how risks can impact global B2B distribution networks.