import mlflow


def log_query(question):

    mlflow.set_experiment(
        "AI_Workflow_Assistant"
    )

    with mlflow.start_run():

        mlflow.log_param(
            "question",
            question
        )