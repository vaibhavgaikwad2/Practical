// Assignment 3: Bank account smart contract.
// Demo only: use Remix VM or a testnet; never real funds.
 // SPDX-License-Identifier: MIT
pragma solidity ^0.8.20;

contract BankAccount {
    mapping(address => uint256) private balances;
    event Deposited(address indexed customer, uint256 amount);
    event Withdrawn(address indexed customer, uint256 amount);

    function deposit() external payable {
        require(msg.value > 0, "Deposit must be greater than zero");
        balances[msg.sender] += msg.value;
        emit Deposited(msg.sender, msg.value);
    }

    function withdraw(uint256 amountWei) external {
        require(amountWei > 0, "Amount must be greater than zero");
        require(balances[msg.sender] >= amountWei, "Insufficient balance");
        balances[msg.sender] -= amountWei;
        (bool ok, ) = payable(msg.sender).call{value: amountWei}("");
        require(ok, "Transfer failed");
        emit Withdrawn(msg.sender, amountWei);
    }

    function showBalance() external view returns (uint256) {
        return balances[msg.sender];
    }
}
