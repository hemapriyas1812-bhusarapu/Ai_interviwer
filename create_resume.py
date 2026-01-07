from docx import Document

doc = Document()
doc.add_heading('Hemapriya', 0)

doc.add_heading('Summary', level=1)
doc.add_paragraph('Generative AI enthusiast with experience in LLM integration, Groq LPU inference, and Voice-to-Voice automation.')

doc.add_heading('Experience', level=1)
doc.add_paragraph('AI Developer at Innovatech Solutions (2021-Present)')
doc.add_paragraph('- Developed AI-driven applications using Groq LPU for optimized performance.')
doc.add_paragraph('- Integrated large language models for various NLP tasks.')
doc.add_paragraph('- Implemented Voice-to-Voice systems for enhanced user interaction.')

doc.add_heading('Skills', level=1)
doc.add_paragraph('Python, Groq LPU, Large Language Models, Speech Recognition, Text-to-Speech, AI Integration')

doc.save('dummy_resume.docx')
print("Created dummy_resume.docx")
