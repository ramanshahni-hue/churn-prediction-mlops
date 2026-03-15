import gradio as gr
import pickle

model = pickle.load(open("model.pkl","rb"))

def predict(age,bill,tenure):
    prediction = model.predict([[age,bill,tenure]])
    if prediction[0] == 1:
        return "Customer Will Leave"
    else:
        return "Customer Will Stay"

demo = gr.Interface(
    fn=predict,
    inputs=["number","number","number"],
    outputs="text",
    title="Customer Churn Prediction System"
)

demo.launch()