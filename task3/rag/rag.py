
import os

POLICY_FILE = os.path.join(
    os.path.dirname(__file__),
    "..",
    "data",
    "delay_policy.txt"
)

def load_policy():
    with open(POLICY_FILE, "r", encoding="utf-8") as file:
        return file.read()


def search_policy(question):
    policy = load_policy()

    chunks = policy.split("\n\n")

    keywords = question.lower().split()

    results = []

    for chunk in chunks:
        score = sum(
            1 for word in keywords
            if word in chunk.lower()
        )

        if score > 0:
            results.append((score, chunk))

    results.sort(reverse=True)

    if not results:
        return {
            "answer": "I don't know based on the delay policy.",
            "source": "delay_policy.txt"
        }

    return {
        "answer": results[0][1],
        "source": "delay_policy.txt"
    }


if __name__ == "__main__":
    question = input("Ask a shipment policy question: ")

    result = search_policy(question)

    print("\nAnswer:")
    print(result["answer"])

    print("\nSource:")
    print(result["source"])


