# Import the function that loads environment variables from .env
from dotenv import load_dotenv

# Load the environment variables from the project's .env file
load_dotenv()
# Import Pandas to read and process CSV files
import pandas as pd

# Import Path to manage file locations
from pathlib import Path

# Get the main project folder location
PROJECT_DIR = Path(__file__).resolve().parent.parent

# Define the folder containing the analysis CSV files
DATA_DIR = PROJECT_DIR / "data"


# Define a function to load all business analysis files
def load_business_data():

    # Create an empty dictionary to store all datasets
    business_data = {}

    # Define the names of all analysis CSV files
    file_names = [
        "kpi_summary",
        "category_analysis",
        "region_analysis",
        "segment_analysis",
        "monthly_sales",
        "yearly_analysis",
        "product_analysis",
        "discount_analysis",
        "customer_analysis",
        "forecast_df"
    ]

    # Loop through each CSV filename
    for file_name in file_names:

        # Create the complete path of the CSV file
        file_path = DATA_DIR / f"{file_name}.csv"

        # Check whether the CSV file exists
        if file_path.exists():

            # Read the CSV file into a Pandas DataFrame
            business_data[file_name] = pd.read_csv(file_path)

            # Print a success message
            print(f"{file_name}.csv loaded successfully")

        else:

            # Print a message if the file is missing
            print(f"Missing file: {file_name}.csv")

    # Return all successfully loaded datasets
    return business_data


# Run this section when the file is executed directly
if __name__ == "__main__":

    # Load all business analysis datasets
    data = load_business_data()

    # Display the total number of loaded files
    print("\nTotal files loaded:", len(data))






# Import the Gemini SDK
from google import genai

# Import the operating system module
import os

# Define a function to generate an answer using Gemini
def generate_answer(question, relevant_data):

    # Create the Gemini API client using the saved environment variable
    client = genai.Client(api_key=os.getenv("GEMINI_API_KEY"))

    # Create instructions for Gemini
    prompt = f"""
    You are an AI Business Analyst.

    Answer the user's business question using only the
    business data provided below.

    Do not invent numbers or facts.

    If the answer is not available in the data,
    clearly say that the information is unavailable.

    Explain the answer in simple business language.

    Business Data:
    {relevant_data}

    User Question:
    {question}
    """

    # Send the prompt to the Gemini model
    response = client.models.generate_content(
       
        model="gemini-3.5-flash-lite",
        contents=prompt
    )
   

    # Return Gemini's generated answer
    return response.text






# Define a function to retrieve relevant business data
def get_relevant_data(question, business_data):

    # Convert the question into lowercase for easier matching
    question = question.lower()

    # Check whether the question is about categories
    if "categor" in question:

        # Get the category analysis dataset
        df = business_data["category_analysis"]

        # Find the category with the highest sales
        if "highest sales" in question or "most sales" in question:
            result = df.loc[df["Total_Sales"].idxmax()]

        # Find the category with the highest profit
        elif "highest profit" in question or "most profit" in question:
            result = df.loc[df["Total_Profit"].idxmax()]

        # Find the category with the lowest profit
        elif "lowest profit" in question or "least profit" in question:
            result = df.loc[df["Total_Profit"].idxmin()]

        # Return the category analysis if no specific ranking is requested
        else:
            result = df

        # Convert the result into text
        return result.to_string()

    # Check whether the question is about regions
    elif "region" in question:

        # Get the regional analysis dataset
        df = business_data["region_analysis"]

        # Find the region with the highest sales
        if "highest sales" in question or "most sales" in question:
            result = df.loc[df["Total_Sales"].idxmax()]

        # Find the region with the highest profit
        elif "highest profit" in question or "most profit" in question:
            result = df.loc[df["Total_Profit"].idxmax()]

        # Return all regional data for other region questions
        else:
            result = df

        # Convert the result into text
        return result.to_string()

    # Check whether the question is about products
    elif "product" in question:

        # Get the product analysis dataset
        df = business_data["product_analysis"]

        # Find the product with the highest sales
        if "highest sales" in question or "best selling" in question:
            result = df.loc[df["Total_Sales"].idxmax()]

        # Find the product with the lowest profit
        elif "lowest profit" in question or "highest loss" in question:
            result = df.loc[df["Total_Profit"].idxmin()]

        # Return all product data for other product questions
        else:
            result = df.sort_values("Total_Sales", ascending=False).head(10)

        # Convert the result into text
        return result.to_string()

    # Check whether the question is about customer segments
    elif "segment" in question:

        # Get the customer segment analysis dataset
        df = business_data["segment_analysis"]

        # Return the segment analysis
        return df.to_string()

    # Check whether the question is about monthly sales
    elif "monthly" in question or "month" in question:

        # Get the monthly sales dataset
        df = business_data["monthly_sales"]

        # Return the latest monthly sales records
        return df.tail(12).to_string(index=False)

    # Check whether the question is about yearly sales
    elif "yearly" in question or "year" in question:

        # Get the yearly analysis dataset
        df = business_data["yearly_analysis"]

        # Return the yearly analysis
        return df.to_string(index=False)

    # Check whether the question is about discounts
    elif "discount" in question:

        # Get the discount analysis dataset
        df = business_data["discount_analysis"]

        # Return the discount analysis
        return df.to_string(index=False)

    # Check whether the question is about customers
    elif "customer" in question:

        # Get the customer analysis dataset
        df = business_data["customer_analysis"]

        # Return the top 10 customers by sales
        return df.sort_values(
            "Total_Sales", ascending=False
        ).head(10).to_string(index=False)

    # Check whether the question is about forecasts
    elif "forecast" in question or "future sales" in question:

        # Get the forecast dataset
        df = business_data["forecast_df"]

        # Return the forecast results
        return df.to_string(index=False)

    # Check whether the question is about overall business KPIs
    elif any(word in question for word in ["overall", "total", "kpi", "average"]):

        # Get the KPI summary dataset
        df = business_data["kpi_summary"]

        # Return the KPI summary
        return df.to_string(index=False)

    # Return a message if the question topic is not recognized
    else:
        return "The requested information was not found in the available business datasets."




# Define the main chatbot response function
def chat_with_business_assistant(question, business_data):

    # Retrieve relevant information from the business datasets
    relevant_data = get_relevant_data(question, business_data)

    # Check whether relevant business information was found
    if relevant_data.startswith("The requested information was not found"):

        # Return a helpful message without calling Gemini
        return "I could not identify the relevant business data. Please ask about sales, profit, products, regions, customers or forecasts."

    # Generate an AI answer using Gemini and the retrieved data
    answer = generate_answer(question, relevant_data)

    # Return the final chatbot answer
    return answer
