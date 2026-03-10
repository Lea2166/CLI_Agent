import os
import gradio as gr
from groq import Groq  
from dotenv import load_dotenv

# טעינת הגדרות
load_dotenv()

# אתחול הלקוח של Groq
# הוא ימשוך אוטומטית את המפתח מה-env אם קראת לו GROQ_API_KEY
client = Groq(api_key=os.getenv("GROQ_API_KEY"))

def generate_cli(user_instruction):
    # נתיב לקובץ הפרומפט (מומלץ להשתמש בנתיב יחסי בטוח)
    prompt_path = os.path.join("prompts", "prompt_v3.md")
    
    try:
        # קריאת הפרומפט
        with open(prompt_path, "r", encoding="utf-8") as f:
            system_prompt = f.read().strip()
            
        # יצירת הבקשה ל-Groq
        response = client.chat.completions.create(
            model="llama-3.3-70b-versatile", 
            messages=[
                {"role": "system", "content": system_prompt},
                {"role": "user", "content": user_instruction}
            ],
            temperature=0  # חשוב ל-CLI: אנחנו רוצים תשובה דטרמיניסטית ולא "יצירתית"
        )
        
        return response.choices[0].message.content.strip()
        
    except FileNotFoundError:
        return "❌ שגיאה: קובץ הפרומפט 'prompt_v3.md' לא נמצא בתיקיית prompts"
    except Exception as e:
        return f"❌ שגיאה: {str(e)}"

# ממשק Gradio משופר
demo = gr.Interface(
    fn=generate_cli,
    inputs=gr.Textbox(
        label="הוראה בשפה טבעית", 
        placeholder="למשל: תמחק את כל קבצי ה-tmp בתיקיית downloads",
        lines=2
    ),
    outputs=gr.Code(label="פקודת CLI מוצעת", language="sh"), # language="sh" נותן צביעה יפה לקוד
    title="🤖 סוכן ה-CLI של Groq",
    description="הפוך הוראות אנושיות לפקודות טרמינל בשניות.",
    theme=gr.themes.Soft() # עיצוב נעים יותר
)

if __name__ == "__main__":
    demo.launch()