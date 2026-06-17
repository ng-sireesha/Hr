import mlflow

mlflow.set_tracking_uri(
    "sqlite:///mlflow.db"
)

experiment = mlflow.set_experiment(
    "HR_Knowledge_Assistant"
)

print(
    "Experiment ID:",
    experiment.experiment_id
)


class MLflowService:

    @staticmethod
    def log_chat_request(
        question: str,
        chunk_count: int,
        latency: float
    ):

        print("===== MLFLOW START =====")
        print(
            "Tracking URI:",
            mlflow.get_tracking_uri()
        )

        with mlflow.start_run():

            mlflow.log_param(
                "question",
                question
            )

            mlflow.log_metric(
                "chunk_count",
                chunk_count
            )

            mlflow.log_metric(
                "latency_seconds",
                latency
            )

        print("===== MLFLOW END =====")

    @staticmethod
    def log_feedback(
        rating: int,
        answer_id: int = None
    ):

        print("===== FEEDBACK START =====")

        with mlflow.start_run():

            mlflow.log_metric(
                "user_rating",
                rating
            )
            
            if answer_id is not None:
                mlflow.log_param(
                    "answer_id",
                    answer_id
                )

        print("===== FEEDBACK END =====")