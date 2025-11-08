import gradio as gr
from mylib.calculator import add

def sum(x, y):
    # Convert string inputs to numbers
    try:
        num1 = float(x)
        num2 = float(y)
        added_value = add(num1, num2)  # Example usage of the add function from mylib.calculator
        return str(added_value)
    except ValueError:
        return "Please enter valid numbers"

demo = gr.Interface(
    fn=sum,  # Pass the function reference, don't call it
    inputs=[
        gr.Number(label="First Number"),
        gr.Number(label="Second Number")
    ],
    outputs=gr.Textbox(label="Sum"),
    title="Sum App"
)

if __name__ == "__main__":
    demo.launch()