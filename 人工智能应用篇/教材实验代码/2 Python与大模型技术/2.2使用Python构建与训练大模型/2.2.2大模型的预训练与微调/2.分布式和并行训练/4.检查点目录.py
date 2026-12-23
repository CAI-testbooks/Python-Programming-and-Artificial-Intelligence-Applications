if os.path.exists(transformed_ckpt_dir) and config.local_rank == 0:
    shutil.rmtree(transformed_ckpt_dir)  # 删除已有的检查点文件
    os.makedirs(strategy_dir, exist_ok=True)  # 创建策略目录
    os.makedirs(transformed_ckpt_dir, exist_ok=True)  # 创建检查点目录
