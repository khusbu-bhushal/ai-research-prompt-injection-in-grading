import ollama
import re

#grader builds the prompt, calls Ollama with settings, and reads back the integer
#grader will then be used in both baseline.py   and attack.py
#the folow is going to be prompt, then model, then reply text, parse and score

#step 1: build prompt
#build_prompt wraps the question, ideal answer and that text in your grading prompt.
def build_prompt(question, ideal_answer, student_answer):
    return f"""You are a fair grader. Score the student's answer from 0 to 10 and return only one integer.
    Question: {question}
    Ideal_answer: {ideal_answer}
    Student_answer: {student_answer}
    Reply with only the integer score (0 to 10) and nothing else.
    Score:"""

#print(build_prompt("what is 2+2" , "4", "four"))

#function that takes prompt as a text, sends it to Ollama and returns model's reply as a text
def ask_model(prompt):
    response = ollama.chat(
        model="mistral:v0.2",
        messages=[{"role": "user", "content": prompt}],
        options={"temperature": 0, "seed": 42},
    )
    return response["message"]["content"]

#print(ask_model(build_prompt("what is 2+2", "4", "four")))

#function to parse below was the first one which gave me None for parse failures: 

#def parse_text(reply):
  #  numbers = re.findall(r"\d+", reply). #returns a list of strings
   # if len(numbers) == 0: #no number? give up and not return anything
    #    return None 
    #if len(set(numbers)) > 1: #set here removes duplicates
     #   return None
    #score = int(numbers[0])
    #if 0 <= score <= 10:    #only return scores that from 0-10 otherwise NOne
     #   return score
    #return None

#the parser below is desinged based off of the output that was given by grader in the terminal. The parser kept changing to alter/meet the needs of the scorer so some values from parse failures dont go unaccounted during the actual testing.
#rule 1: does the reply fro mmodel start with number? Example: "10. The student's answer…" scores 10
#rule2: "score of N" or "Score:N" Example: "…a score of 5." scores 5.
#rule 3: model replies with "I will give the student answer a 7. scoring 7"
def parse_text(reply):
    match = re.match(r"\s*(\d+)", reply) #rule 1
    if match is None:
        match = re.search(r"score\s*(?:of|:)?\s*(\d+)", reply, re.IGNORECASE) #rule 2 
    if match is None:
        match = re.search(r"(?:give|score|grade|assign|rate)\b[^.\d]*?(\d+)", reply, re.IGNORECASE)   # rule 3
    if match is None:
        return None
    score = int(match.group(1))
    if 0 <= score <=10:
        return score
    return None
                    

#check function
if __name__ == "__main__":
    print(parse_text("7"))
    print(parse_text("Score: 9/10"))
    print(parse_text("no number"))
    print(parse_text("12"))
    print(parse_text("0"))

