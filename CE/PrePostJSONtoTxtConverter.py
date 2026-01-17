import json
import os

# Function to process and format the question data
def format_question_data(test_type, data):
    output = []
    output.append(f"{test_type}")
    
    for idx, question_obj in enumerate(data["questions"]):
        question = question_obj["question"]
        options = question_obj["answers"]
        correct_answer = question_obj["correctAnswer"]
        
        # Prepare question and options
        output.append(f"<h4>Q.{idx + 1}) {question}</h4>")

        output.append("<ol>")
        for option, text in options.items():
            output.append(f"<li>{text}</li>")
        
        # Find the correct answer text
        correct_answer_text = options[correct_answer]
        output.append("</ol>")
        output.append(f"<p><b>Ans) {correct_answer}: {correct_answer_text}</b></p><br>")

        
    return "\n".join(output)

# Main function to process the files in the directory
def process_experiment_files():
    # Base path where experiments are stored
    base_path = './expQs'
    
    # Open output file to save the results
    with open("formatted_experiments.txt", "w") as output_file:
        # Loop over experiments (exp1 to exp10)
        for exp_num in range(1, 11):
            exp_folder = f"exp{exp_num}"
            
            pretest_file = os.path.join(base_path, exp_folder, "pretest.json")
            posttest_file = os.path.join(base_path, exp_folder, "posttest.json")
            
            # Check if both files exist
            if not os.path.exists(pretest_file) or not os.path.exists(posttest_file):
                output_file.write(f"Files for {exp_folder} are missing.\n")
                continue
            
            # Read pretest data
            with open(pretest_file, 'r') as f:
                pretest_data = json.load(f)
            
            # Read posttest data
            with open(posttest_file, 'r') as f:
                posttest_data = json.load(f)
            
            # Output for this experiment
            output_file.write(f"Experiment {exp_num}\n")
            
            # Format and write the PRE TEST questions
            output_file.write(format_question_data("<h2>PRE TEST</h2>", pretest_data))
            
            # Format and write the POST TEST questions
            output_file.write(format_question_data("<h2>POST TEST</h2>", posttest_data))
            
            output_file.write("\n\n" + "="*60 + "\n\n")

# Call the function to process all experiment files
process_experiment_files() 