# build_network.R
args <- commandArgs(trailingOnly = TRUE)

if (length(args) < 5) {
  stop("参数不足：build_network 需要 5 个位置参数。")
}

# 变量映射
var_mol_file    <- args[1]  # before.csv 路径
var_trans_file  <- args[2]  # 转换数据库 (csv) 路径
var_error_term  <- as.numeric(args[3]) # 质量容差
var_output_dir  <- args[4]  # 输出目录路径
var_mass_digits <- as.integer(args[5]) # 小数位数

library(domnet)

tryCatch({
  build_mass_pmd_network(
    mol_file    = var_mol_file,
    trans_file  = var_trans_file,
    error_term  = var_error_term,
    output_dir  = var_output_dir,
    mass_digits = var_mass_digits
  )
  cat("SUCCESS")
}, error = function(e) {
  message("R Error (build_network): ", e$message)
  quit(status = 1)
})