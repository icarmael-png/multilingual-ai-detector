
# NEUROSCAN Training Dataset

This folder is reserved for the labeled datasets used to train and evaluate the AI text detector.

## Dataset format

The main dataset will use CSV format with these columns:

- text: The actual text sample.
- label: human or ai.
- language: en, fil, or tl_en.
- group_id: An identifier for related samples.
- genre: The type of writing.
- generator: The AI model name, or human_source.

## Dataset rules

- Use permitted, properly sourced text.
- Keep human and AI samples balanced where possible.
- Include English, Filipino, and Taglish.
- Separate related samples when creating training and testing sets.
- Never use private student writing without permission.

No trained model or detection accuracy is claimed until proper testing is completed.
