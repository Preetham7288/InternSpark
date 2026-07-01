from flask import Flask, render_template, request, redirect

app = Flask(__name__)

notes = []


@app.route("/", methods=["GET", "POST"])
def home():
    if request.method == "POST":
        note = request.form.get("note")

        if note:
            notes.append(note)

    search = request.args.get("search", "")

    if search:
        filtered_notes = [
            note for note in notes
            if search.lower() in note.lower()
        ]
    else:
        filtered_notes = notes

    return render_template(
        "index.html",
        notes=filtered_notes,
        count=len(notes),
        search=search
    )


@app.route("/delete/<int:index>")
def delete(index):
    if 0 <= index < len(notes):
        notes.pop(index)

    return redirect("/")


@app.route("/edit/<int:index>", methods=["GET", "POST"])
def edit(index):

    if index < 0 or index >= len(notes):
        return redirect("/")

    if request.method == "POST":
        notes[index] = request.form.get("updated_note")
        return redirect("/")

    return render_template(
        "edit.html",
        note=notes[index],
        index=index
    )


if __name__ == "__main__":
    app.run(debug=True)