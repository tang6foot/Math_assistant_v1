from flask import Flask, render_template, request, redirect, url_for
from llm import generate_response
from rag import build_context
from database import (
    create_table,
    create_chat_history_table,
    save_chat_message,
    get_recent_chat_history,
    clear_chat_history,
)

app = Flask(__name__)

create_table()
create_chat_history_table()

@app.route("/", methods=["GET", "POST"])
def index():
    user_message = ""
    bot_response = ""
    context = ""
    sources = []
    history = get_recent_chat_history(limit=10)

    if request.method == "POST":
        user_message = request.form.get("message", "").strip()

        if user_message:
            context, sources = build_context(user_message)

            save_chat_message("user", user_message)
            bot_response = generate_response(user_message)
            save_chat_message("assistant", bot_response)

            history = get_recent_chat_history(limit=10)

    return render_template(
        "index.html",
        user_message=user_message,
        bot_response=bot_response,
        context=context,
        sources=sources,
        history=history
    )
@app.route("/clear", methods=["POST"])
def clear():
    clear_chat_history()
    return redirect(url_for("index"))

if __name__ == "__main__":
    app.run(debug=True)