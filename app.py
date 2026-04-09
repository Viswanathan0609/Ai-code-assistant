import streamlit as st
import traceback
import contextlib
import io
import re

st.set_page_config(page_title="AI Code Assistant & Error Analyzer", layout="wide")

# ---------- Helper Functions ----------
def analyze_error(error_text: str):
    """Basic AI-style error analyzer using pattern matching."""
    suggestions = []

    if "SyntaxError" in error_text:
        suggestions.append("🔹 Check for missing colons, brackets, quotes, or wrong indentation.")
    if "NameError" in error_text:
        suggestions.append("🔹 A variable/function name is used before defining it.")
    if "TypeError" in error_text:
        suggestions.append("🔹 Check data types. You may be mixing string, int, list, etc.")
    if "IndexError" in error_text:
        suggestions.append("🔹 Your list index is out of range. Verify list length.")
    if "KeyError" in error_text:
        suggestions.append("🔹 The dictionary key does not exist. Use dict.get() safely.")
    if "ModuleNotFoundError" in error_text:
        suggestions.append("🔹 Install the missing package using pip install package_name.")
    if "IndentationError" in error_text:
        suggestions.append("🔹 Fix spacing/tabs alignment in loops, functions, or conditions.")

    if not suggestions:
        suggestions.append("🔹 Review the traceback line number and verify the logic around it.")

    return "\n".join(suggestions)


def explain_code(code: str):
    """Simple AI-like code explainer."""
    lines = code.strip().split("\n")
    explanation = []

    for line in lines[:10]:
        stripped = line.strip()
        if stripped.startswith("def "):
            fn_name = stripped.split("def ")[1].split("(")[0]
            explanation.append(f"• Defines a function named '{fn_name}'.")
        elif stripped.startswith("for "):
            explanation.append("• Uses a loop to repeat operations.")
        elif stripped.startswith("if "):
            explanation.append("• Applies conditional logic.")
        elif "=" in stripped and "==" not in stripped:
            explanation.append("• Assigns a value to a variable.")
        elif stripped.startswith("print"):
            explanation.append("• Displays output to the console.")

    if not explanation:
        explanation.append("• This code contains custom logic. Review function flow step by step.")

    return "\n".join(explanation)


def run_python_code(code: str):
    output_buffer = io.StringIO()
    error_text = None

    try:
        with contextlib.redirect_stdout(output_buffer):
            exec(code, {})
    except Exception:
        error_text = traceback.format_exc()

    return output_buffer.getvalue(), error_text


# ---------- UI ----------
st.title("🤖 AI Code Assistant & Error Analyzer")
st.write("Paste Python code, run it, detect errors, and get AI-based suggestions.")

sample_code = """# Example
for i in range(5)
    print(i)
"""

code = st.text_area("✍️ Enter your Python code", value=sample_code, height=300)

col1, col2 = st.columns(2)

with col1:
    if st.button("▶ Run Code"):
        output, error = run_python_code(code)

        if output:
            st.success("✅ Code Executed Successfully")
            st.code(output, language="text")

        if error:
            st.error("❌ Error Found")
            st.code(error, language="python")

            st.subheader("🧠 AI Error Analysis")
            st.info(analyze_error(error))

with col2:
    if st.button("💡 Explain Code"):
        st.subheader("📘 AI Code Explanation")
        st.write(explain_code(code))

st.divider()
st.subheader("🚀 Deployment Steps")
st.markdown("""

