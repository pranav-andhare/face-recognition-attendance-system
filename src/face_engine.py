from insightface.app import FaceAnalysis


def load_face_model():

    """
    Loads InsightFace face recognition model.
    Used by registration and attendance modules.
    """

    app = FaceAnalysis()

    app.prepare(
        ctx_id=0,
        det_size=(640, 640)
    )

    return app