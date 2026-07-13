from fastembed import TextEmbedding
import numpy as np
import seaborn as sns
import matplotlib.pyplot as plt

embedder = TextEmbedding(model_name="nomic-ai/nomic-embed-text-v1.5")

def embed(chunks):
    if len(chunks) == 0:
        return []
    elif len(chunks) == 1:
        return list(embedder.embed([chunks]))
    else:
        return list(embedder.embed(chunks))

def calc_cosine_sim(vector1, vector2):
    dot_product = np.dot(vector1, vector2)
    norm_vector1 = np.linalg.norm(vector1)
    norm_vector2 = np.linalg.norm(vector2)

    if norm_vector1 == 0 or norm_vector2 == 0:
        return 0.0

    return dot_product / (norm_vector1 * norm_vector2)

def plot_similarity_matrix(chunks, labels):
    embeddings = embed(chunks)

    n = len(chunks)
    similarity_matrix = np.zeros((n, n))

    for i in range(n):
        for j in range(n):
            similarity_matrix[i, j] = calc_cosine_sim(embeddings[i], embeddings[j])

    plt.figure(figsize=(13, 10))

    sns.heatmap(similarity_matrix, annot=True, fmt=".2f",
                xticklabels=labels, yticklabels=labels, vmin=0.0, vmax=1.0)

    plt.tight_layout()
    plt.show()

def test():
    Testing_set = {
            "Car" : "Car is vehicle, that uses an engine, and have four wheels",
            "Story car" : "Yesterday when I was driving a car I saw you",
            "Person profesion" : "Mark is professional driver",
            "Person food" : "BBQ is Marks favourite food",
            "Person habit" : "Mark likes to sleep a lot",
            "Question person" : "What Mark likes to eat?",
            "Emacs def" : "Emacs is an extensible and highly customizable text editor.",
            "Python RAG" : "I am writing a local RAG system using Python and SQLite.",
            "Doom config" : "How do I configure Org Mode settings in Doom Emacs?",
            "Mars planet" : "Mars is the fourth planet from the Sun and is called the Red Planet.",
            "Moon orbit" : "The Moon orbits the Earth and is responsible for ocean tides.",
            "Space story" : "Yesterday I watched a documentary about astronauts travelling to space.",
            "Cat habit" : "My fluffy cat likes to sleep all day on my warm keyboard.",
            "Dog walk" : "Taking your dog for a long walk is great for physical health.",
            "Question pet" : "What is the healthiest food you can buy for a small puppy?"}

    plot_similarity_matrix(list(Testing_set.values()), list(Testing_set.keys()))


