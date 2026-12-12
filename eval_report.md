# RAG Evaluation Report
Answer model: `llama3.2` | Judge: `llama3.2` | top_k=3 | chunk=60 words | embeddings=ollama

## Averages
| Precision | Recall | Faithfulness | Relevancy |
|---|---|---|---|
| 0.80 | 0.61 | 0.53 | 0.60 |

## Per-question results
| # | Question | Expected | Answer | P | R | F | Rel |
|---|---|---|---|---|---|---|---|
| 1 | What is LLM? | According to the LLM Training Handout, a large language model (LLM) is a neural network trained on very large amounts of text. | [1], (LLM_Training_Handout.pdf, page 3)  According to the LLM Training Handout, a large language model (LLM) is a neural | 1.00 | 1.00 | 1.00 | 1.00 |
| 2 | How many types of LLMs are there? | According to the LLM Training Handout, there are several types of LLMs, including:

1. Base (completion) models
2. Instruction-tuned (chat) models. These two types of models differ in their training objectives and behavior. | Based on the provided context, I don't know based on the provided documents. | 1.00 | 0.62 | 0.00 | 0.00 |
| 3 | What is Token? | Token is a unit of text that represents a single element, such as a word, character, or subword. | According to [1], page 7, a "Token" is a unit of text that represents a single element, such as a word, character, or su | 1.00 | 0.83 | 0.00 | 1.00 |
| 4 | What is embeddings? | An embeddings refer to the process of converting token IDs into vectors, where each vector represents the meaning and relationships of a token in a specific context. These vectors are shaped to group tokens used in similar contexts together, allowing for the encoding of meaning and relationships in a high-dimensional space. In essence, embeddings are a way to represent words or tokens as numerical vectors that capture their semantic meaning and relationships, enabling the model to understand and generate text that is coherent and contextually relevant. | According to the provided context, [1] and [2], embeddings refer to the process of converting token IDs into vectors, wh | 1.00 | 0.57 | 0.67 | 1.00 |
| 5 | How LLMs are created and trained? | The stages of creating and training an LLM are:

1. Data collection, cleaning, and filtering
2. Pre-training foundation (base) model
3. Supervised fine-tuning
4. Alignment using RLHF/DPO | According to [3], (LLM_Training_Handout.pdf, page 9), the stages of creating and training an LLM are:  1. Data collectio | 0.00 | 0.00 | 1.00 | 0.00 |

## Observations
- Questions with missing evidence (recall < 1): [2, 3, 4, 5]
- Questions with noisy retrieval (precision < 0.5): [5]
- Low faithfulness (< 0.7): [2, 3, 4]
- Low relevancy (< 0.7): [2, 5]

## Recommendations
- Low recall: raise top_k, increase chunk overlap, or use a dedicated embedding model (e.g. nomic-embed-text / text-embedding-3-small).
- Low faithfulness: tighten the system prompt, lower temperature, or use a stronger answer model.
- Low relevancy: rewrite/expand the query before retrieval and check chunks are not splitting facts.
- Re-run this script after every change (chunking, model, prompt) and compare against the previous eval_results.json.