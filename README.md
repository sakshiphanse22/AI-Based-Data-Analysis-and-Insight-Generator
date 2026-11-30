# AI-Based Data Analysis and Insight Generator

An interactive Python-based application that analyzes datasets, performs SQL queries, visualizes key findings, and uses Gemini AI to generate automated insights through a Streamlit chatbot.

## Project Overview

This project combines Data Analytics, Python Development, SQL, Data Visualization, and Generative AI to simplify data analysis and help users understand patterns and trends in datasets.

The project is divided into two phases:

### Phase 1: Data Analysis and Visualization
- Imported and analyzed the Superstore dataset using Python.
- Performed data cleaning and exploratory data analysis (EDA) using Pandas and NumPy.
- Used SQLite to perform SQL-based data analysis.
- Generated automated analytical reports using Gemini AI.
- Created an interactive Power BI dashboard.
- Exported processed datasets for visualization and chatbot integration.

### Phase 2: AI-Powered Data Assistant
- Developed an interactive chatbot using Streamlit.
- Integrated Gemini AI for natural-language responses.
- Used Python to identify relevant datasets based on user questions.
- Connected the chatbot to processed CSV files.
- Generated explanations based on the available dataset information.

  <img width="1842" height="856" alt="chatbot 1" src="https://github.com/user-attachments/assets/b7e8b79f-3226-4974-a5e7-c317a5f3fc02" />
  <img width="1012" height="661" alt="chatbot 2" src="https://github.com/user-attachments/assets/a29d3acb-4db1-4f97-968a-ac886baffd29" />


## Technologies Used

- **Programming:** Python
- **Data Analysis:** Pandas, NumPy
- **Database:** SQLite, SQL
- **Visualization:** Power BI, Matplotlib, Seaborn
- **AI Integration:** Google Gemini API
- **Application Framework:** Streamlit
- **Tools:** Kaggle, VS Code, Git, GitHub

## Key Features

- Data cleaning and preprocessing
- Exploratory data analysis
- SQL-based data analysis
- Interactive Power BI dashboard
- AI-generated analytical reports
- Chatbot for asking questions about the dataset
- Automated explanations of analytical findings

## Project Structure

```text
AI-Based-Data-Analysis-and-Insight-Generator/
│
├── Chatbot/
│   ├── app.py
│   └── chatbot_logic.py
│
├── Data/
│   └── Processed CSV files
│
├── Kaggle Notebook/
│   └── Data Analysis Notebook.ipynb
│
├── Power BI Dashboard/
│   └── AI.pbix
│
├── .gitignore
├── requirements.txt
└── README.md
```

## How to Run the Project

### 1. Clone the Repository

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
```

### 2. Navigate to the Project Folder

```bash
cd AI-Based-Data-Analysis-and-Insight-Generator
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure Gemini API Key

Create a `.env` file in the project root directory:

```env
GEMINI_API_KEY=your_api_key_here
```

### 5. Run the Streamlit Application

```bash
streamlit run Chatbot/app.py
```

## Power BI Dashboard

Open the `AI.pbix` file in Power BI Desktop to explore the interactive dashboard.

## Future Enhancements

- Deploy the application online.
- Improve natural-language question understanding.
- Add support for more datasets.
- Explore cloud integration.

## Author

**Sakshi Phanse**

[GitHub](https://github.com/sakshiphanse22)
