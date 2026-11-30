{
  description = "Settings and guidance that connect coding agents to Hulahoop";

  inputs.nixpkgs.url = "github:NixOS/nixpkgs/nixos-unstable";

  outputs = { nixpkgs, ... }:
    let
      systems = [ "x86_64-linux" "aarch64-linux" "aarch64-darwin" ];
      forEach = f: nixpkgs.lib.genAttrs systems (system: f nixpkgs.legacyPackages.${system});
    in {
      # Everything `just test` needs. Hulahoop runs a task's commands in this shell.
      devShells = forEach (pkgs: {
        default = pkgs.mkShell {
          name = "hulahoop-extensions";
          packages = with pkgs; [ just python3 git ];
        };
      });
    };
}
