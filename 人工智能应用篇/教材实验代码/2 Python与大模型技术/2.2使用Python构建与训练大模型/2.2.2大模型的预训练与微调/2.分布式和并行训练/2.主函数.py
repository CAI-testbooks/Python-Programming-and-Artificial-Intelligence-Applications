def main(config):
    """主函数入口"""
    # 初始化context
    init_context(config)

    # 清理已有的检查点文件
    if os.path.exists(transformed_ckpt_dir) and config.local_rank == 0:
        shutil.rmtree(transformed_ckpt_dir)  # 删除目录及内容
        os.makedirs(strategy_dir, exist_ok=True)  # 创建策略目录
        os.makedirs(transformed_ckpt_dir, exist_ok=True)  # 创建检查点目录

    # 检查分布式运行模式
    if config.seed:
        np.random.seed(config.seed)  # 设置随机种子，确保结果可复现

    # 动态切换任务模式
    if config.run_mode == "train":
        trainer = Trainer(args=config, task="text_generation")
        trainer.train(config.train_dataset, config.ckpt, resume=config.resume)
    elif config.run_mode == "finetune":
        if not config.local_checkpoint:
            raise ValueError("在微调模式下，必须指定检查点路径")
        trainer = Trainer(args=config, task="text_generation")
        trainer.finetune(config.train_dataset, config.local_checkpoint)
    elif config.run_mode == "eval":
        trainer = Trainer(args=config, task="text_generation")
        trainer.evaluate(config.eval_dataset, config.ckpt)
    elif config.run_mode == "predict":
        trainer = Trainer(args=config, task="text_generation")
        result = trainer.predict(
            config.input_data, config.ckpt, config.max_length
        )
        print(result)
