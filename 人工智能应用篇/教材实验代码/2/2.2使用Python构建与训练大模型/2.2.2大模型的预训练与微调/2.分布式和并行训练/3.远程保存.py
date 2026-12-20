if check_is_modelarts() and config.remote_save_url:
    logger.info(f"remote_save_url is {config.remote_save_url}, the output file will be uploaded to here.")
    set_remote_save_url(config.remote_save_url)
