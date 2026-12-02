import logging

try:
    import ckan.plugins.toolkit as toolkit  # type: ignore[import-not-found]
except ImportError:  # pragma: no cover
    toolkit = None


log = logging.getLogger(__name__)


def ssl_verification_options():
    if toolkit is not None and toolkit.asbool(
        toolkit.config.get("ckanext.cwbi_harvest.ignore_ss", False)
    ):
        return {"verify": False}
    return {}


def _safe_save(fn, *args, **kwargs):
    try:
        return fn(*args, **kwargs)
    except Exception:
        # Keep a concise log message and full exception traceback for
        # debugging; avoid re-raising to prevent recursive DB errors.
        log.exception("Error while saving harvest log/object; swallowing to avoid recursive DB errors")
        return None
