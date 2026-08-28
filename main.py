from checker import check_sentence_count, check_item_count
from cases import evaluation_cases

model_responses = {
    0: "Photosynthesis is the process by which green plants and some other organisms use sunlight to synthesize foods with the help of chlorophyll. It involves the conversion of carbon dioxide and water into glucose and oxygen. This process is essential for the survival of life on Earth.",
    1: "Python, Java, C++, JavaScript"
}

count_pass = 0
results = []

for case in evaluation_cases:
    if case["constraint_type"] == "sentence_count":
        result = check_sentence_count(model_responses[case["id"]], case["target"])
    elif case["constraint_type"] == "item_count":
        result = check_item_count(model_responses[case["id"]], case["target"])

    case_result = {
        "id": case["id"],
        "prompt": case["prompt"],
        "constraint_type": case["constraint_type"],
        "target": case["target"],
        "model_response": model_responses[case["id"]],
        "result": result
    }
    results.append(case_result)

    if result:
        count_pass += 1
    
    status = "PASS" if result == True else "FAIL"
    print("Case", case["id"],":", status)  # Output: True or False based on the check

accuracy = (count_pass / len(evaluation_cases)) * 100

print("Total Cases Passed:", count_pass, "out of", len(evaluation_cases))
print("Accuracy:", accuracy, "%")
print("Detailed Results:", results)
