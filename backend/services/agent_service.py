from backend.services.nlp_service import (
    generate_comment
)

from backend.services.sentiment_service import (
    analyze_sentiment
)
from backend.services.dataset_memory_service import (
    retrieve_examples,
    positive_memory_index,
    negative_memory_index
)
from backend.utils.logger import logger

def generate_valid_comment(
    summary: str,
    desired_sentiment: str,
    max_attempts: int = 5
):
    logger.info(
    f"Start validation pipeline - sentiment={desired_sentiment}"
    )
    comment = ""

    for attempt in range(max_attempts):
        if desired_sentiment == "positive":
            index = positive_memory_index
        else:
            index = negative_memory_index
        examples = retrieve_examples(
            index,
            summary
            )
        print("\nEXAMPLES RETRIEVED")
        print("=" * 50)

        for e in examples:
            print(e)

        print("=" * 50)

        comment = generate_comment(
            summary,
            desired_sentiment,
            examples
        )

        result = analyze_sentiment(
            comment
        )

        detected_sentiment = result[
            "label"
        ]

        print("=" * 50)

        print(
            f"Attempt: {attempt + 1}"
        )

        print(
            f"Desired: {desired_sentiment}"
        )

        print(
            f"Detected: {detected_sentiment}"
        )

        print(
            f"Comment: {comment}"
        )

        print("=" * 50)

        if (
            detected_sentiment
            ==
            desired_sentiment
        ):
            logger.info(
            f"Comment validated after {attempt + 1} attempt(s)"
            )

            return {

                "comment": comment,

                "validated": True,

                "attempts": attempt + 1
            }
    logger.warning(
    f"Validation failed after {max_attempts} attempt(s)"
    )
    return {

        "comment": comment,

        "validated": False,

        "attempts": max_attempts
    }