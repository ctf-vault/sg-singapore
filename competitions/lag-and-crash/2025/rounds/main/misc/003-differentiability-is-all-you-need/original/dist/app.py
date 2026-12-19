from flask import Flask, render_template, request

import os
import torch
import torch.nn as nn

FLAG = os.getenv("FLAG", "LNC25{fake_flag_for_testing}")


def tokenise(text):
    return [ord(c) for c in text]


class PasswordClassifier(nn.Module):
    def __init__(self, vocab_size, embed_dim, hidden_dim, output_dim):
        super(PasswordClassifier, self).__init__()
        self.embedding = nn.Embedding(vocab_size, embed_dim)
        self.lstm = nn.LSTM(embed_dim, hidden_dim, batch_first=True)
        self.fc = nn.Linear(hidden_dim, output_dim)
        self.sigmoid = nn.Sigmoid()

    def forward(self, x):
        embedded = self.embedding(x)
        lstm_out, (h_n, _) = self.lstm(embedded)
        final_feature = h_n[-1]
        out = self.fc(final_feature)
        return self.sigmoid(out)


vocab_size = 128
embed_dim = 50
hidden_dim = 64
output_dim = 1
seq_length = 128

classifier = PasswordClassifier(vocab_size, embed_dim, hidden_dim, output_dim)
classifier.load_state_dict(torch.load("weights.pth", map_location="cpu"))
classifier.eval()
for param in classifier.parameters():
    param.requires_grad = False

app = Flask(__name__)


@app.route("/")
def index():
    return render_template("index.html")


@app.route("/login", methods=["POST"])
def login():
    password = request.form.get("password", "")

    if password == "":
        return "Empty password field!", 400

    password_tok = torch.tensor([tokenise(password)])
    output = classifier(password_tok)[0]

    probability = float(output.item())
    is_correct = probability > 0.999

    return render_template(
        "login.html",
        is_correct=is_correct,
        probability=probability,
        flag=FLAG if is_correct else "",
    )
