import gradio as gr
import random

numbers = []

def generate_list():
    global numbers
    numbers = sorted(random.sample(range(1, 100), 10))
    return numbers

def search_number(target):
    global numbers

    if not numbers:
        return "Click 'Generate List' first."

    try:
        target = int(target)
    except:
        return "Enter a valid number."

    left = 0
    right = len(numbers) - 1
    steps = ""

    while left <= right:
        mid = (left + right) // 2
        steps += f"Checking middle value: {numbers[mid]}\n"

        if numbers[mid] == target:
            steps += f"Found {target}!"
            return steps

        elif numbers[mid] < target:
            steps += "Going right\n"
            left = mid + 1
        else:
            steps += "Going left\n"
            right = mid - 1

    steps += "Number not found"
    return steps

with gr.Blocks() as demo:
    gr.Markdown("# Binary Search Detective")

    btn = gr.Button("Generate List")
    output_list = gr.Textbox(label="List")

    target = gr.Textbox(label="Enter number")
    result = gr.Textbox(label="Steps")

    search_btn = gr.Button("Search")

    btn.click(generate_list, outputs=output_list)
    search_btn.click(search_number, inputs=target, outputs=result)

demo.launch()