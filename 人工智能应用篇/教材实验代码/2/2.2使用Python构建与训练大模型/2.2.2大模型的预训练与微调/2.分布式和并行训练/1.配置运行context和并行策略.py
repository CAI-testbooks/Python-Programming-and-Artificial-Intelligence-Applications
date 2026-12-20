def context_init (use_parallel=False, optimizer_parallel=False) :
    """ 初始化context环境 """
    from mindspore import context
    from mindspore.communication import ParallelContextConfig

    # 配置运行 context
    context_config = ContextConfig(
        mode=0,                             # Graph模式,提高计算效率
        device_target="Ascend",             # 指定硬件设备为 Ascend
        device_id=0                         # 硬件设备 ID
    )

    # 配置并行策略
    parallel_config = None
    if use_parallel:
        parallel_config = ParallelContextConfig(        # 半自动并行模式
        parallel_mode = "SEMI_AUTO_PARALLEL",             # 是否归一化梯度
        gradient_norm = False,                            #优化器并行
        enable_parallel_optimizer = optimizer_parallel,   # 是否使用全批处理
        full_batch = True
        )
    
    # 初始化 context
    init_context(
        use_parallel = use_parallel,
        context_config = context_config,
        parallel_config = parallel_config
    )