# CrewAI Bedrock Simple Agent Example

This example demonstrates how to integrate CrewAI with AWS Bedrock to build a simple AI agent system. It sets up a single AI agent powered by an AWS Bedrock large language model (LLM) to perform a research task. The agent will use Bedrock's capabilities to process information and generate a summary of AI trends.

## Language

`python`

## How to Run

1. Install dependencies: `pip install crewai langchain-aws boto3`
2. Set your AWS credentials and region as environment variables (e.g., `export AWS_ACCESS_KEY_ID='YOUR_KEY'`, `export AWS_SECRET_ACCESS_KEY='YOUR_SECRET'`, `export AWS_REGION_NAME='us-east-1'`). Ensure your AWS account has access to the `anthropic.claude-3-sonnet-20240229-v1:0` model in the specified region.
3. Run the script: `python main.py`

## Original Article

This example accompanies the Turkish article: [CrewAI ve AWS Bedrock ile Yapay Zeka Ajanı Yapımı](https://fatihsoysal.com/blog/crewai-ve-aws-bedrock-ile-yapay-zeka-ajani-yapimi/).

## License

MIT — see [LICENSE](LICENSE).
