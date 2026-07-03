import os
from crewai import Agent, Task, Crew, Process
from langchain_aws import ChatBedrock

# --- AWS Bedrock Configuration ---
# Ensure your AWS credentials (AWS_ACCESS_KEY_ID, AWS_SECRET_ACCESS_KEY)
# and region (AWS_REGION_NAME) are set as environment variables.
# Example: export AWS_REGION_NAME="us-east-1"

# Initialize Bedrock LLM. We'll use Anthropic Claude 3 Sonnet.
# Make sure the model is available in your specified AWS region
# and your AWS account has access to it.
bedrock_llm = ChatBedrock(
    model_id="anthropic.claude-3-sonnet-20240229-v1:0",
    region_name=os.getenv("AWS_REGION_NAME", "us-east-1"), # Default to us-east-1 if not set
    streaming=True # Enable streaming for better user experience
)

# --- Define AI Agents ---
# An agent is an autonomous entity with a role, goal, and backstory.
# It's assigned an LLM to power its reasoning.
researcher = Agent(
    role='Senior AI Research Analyst',
    goal='Discover and summarize the latest significant advancements in AI',
    backstory='An expert in artificial intelligence research, capable of sifting through vast amounts of information to find key insights and trends.',
    verbose=True,
    allow_delegation=False,
    llm=bedrock_llm # Assign the AWS Bedrock LLM to this agent
)

# --- Define Tasks ---
# A task is a specific job assigned to an agent, with a clear description
# and expected output format.
research_task = Task(
    description='Identify the top 3 emerging AI trends in the last 6 months, focusing on their practical applications and potential impact on various industries.',
    expected_output='A concise report (3-5 paragraphs) detailing each of the identified trends, their current applications, and projected future impact. The report should be easy to understand for a non-technical audience.',
    agent=researcher # Assign this task to the 'researcher' agent
)

# --- Instantiate and Run the Crew ---
# A Crew orchestrates agents and tasks to achieve a common goal.
# Process.sequential means tasks are executed one after the other.
crew = Crew(
    agents=[researcher],
    tasks=[research_task],
    process=Process.sequential, # Defines the execution flow of tasks
    verbose=2 # Set to 1 for less verbose, 2 for full output
)

# Kick off the crew's work and get the final result.
print("\n--- Crew starting its work with AWS Bedrock LLM ---")
result = crew.kickoff()

print("\n################################################")
print("Crew's final output:")
print("################################################\n")
print(result)
