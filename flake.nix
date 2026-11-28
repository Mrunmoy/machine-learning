# SPDX-License-Identifier: MIT
# Copyright (c) 2026 Mrunmoy <mrunmoy@gmail.com>
{
  description = "Allocation-free C++20 machine learning development environment";
  inputs = {
    nixpkgs.url = "github:NixOS/nixpkgs/nixos-24.05";
    flake-utils.url = "github:numtide/flake-utils";
  };
  outputs = { self, nixpkgs, flake-utils }:
    flake-utils.lib.eachSystem [ "x86_64-linux" "aarch64-linux" ] (system:
      let pkgs = import nixpkgs { inherit system; };
      in {
        devShells.default = pkgs.mkShell {
          name = "ml-dev";
          packages = with pkgs; [
            gcc clang clang-tools gcc-arm-embedded binutils
            cmake ninja gtest gdb python3 gcovr git
          ];
          ML_DEV_SHELL = "1";
        };
      });
}
