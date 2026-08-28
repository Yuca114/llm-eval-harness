evaluation_case_1 = {
    "id": 0,
    "prompt": "Explain photosynthesis in exactly three sentences",
    "constraint_type": "sentence_count",
    "target": 3
}

evaluation_case_2 = {
    "id": 1,
    "prompt": "Name exactly five programming languages with the following format: language_1, language_2, language_3, language_4, language_5",
    "constraint_type": "item_count",
    "target": 5
}

evaluation_cases = []
evaluation_cases.append(evaluation_case_1)
evaluation_cases.append(evaluation_case_2)

#print(evaluation_cases)
#print(evaluation_cases[1]["prompt"]) #Unique Prompt

