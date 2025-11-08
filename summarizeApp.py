import gradio as gr
from transformers import pipeline

# Initialize the summarization pipeline
model = pipeline(
    "summarization",
    model="sshleifer/distilbart-cnn-12-6",
    revision="a4f8f3e",
)

def predict(prompt):
    if not prompt or len(prompt.strip()) < 10:
        return "Please enter a longer text to summarize (at least 10 characters)"
    
    # Generate summary using the pipeline
    result = model(prompt, max_length=400, min_length=30, do_sample=False)
    return result[0]['summary_text']

# Create an interface for the model
demo = gr.Interface(
    fn=predict,
    inputs=gr.Textbox(
        lines=8,
        label="Text to Summarize",
        placeholder="Enter your text here (minimum 10 characters)..."
    ),
    outputs=gr.Textbox(label="Summary"),
    title="Text Summarization",
    description="This app uses DistilBART-CNN to create concise summaries of longer texts."
)

if __name__ == "__main__":
    demo.launch()
