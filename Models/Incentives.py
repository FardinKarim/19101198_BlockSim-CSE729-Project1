import math

from InputsConfig import InputsConfig as p # type: ignore
from Models.Consensus import Consensus as c # type: ignore

class Incentives:

    """
	 Defines the rewarded elements (block + transactions), calculate and distribute the rewards among the participating nodes
    """
    def distribute_rewards():
        for bc in c.global_chain:
            for m in p.NODES:
                if bc.miner == m.id:
                    m.blocks +=1
                    halvings = bc.depth // p.HalvingInterval          # how many halvings have occurred by this block's depth
                    reward = math.floor(p.Breward / (2 ** halvings))  # reward halves each interval, floors to 0 eventually
                    # print(f"Block depth {bc.depth}: halvings={halvings}, reward={reward}")  # temporary debug line
                    m.balance += reward                               # CHANGED from p.Breward
                    # m.balance += p.Breward # increase the miner balance by the block reward
                    tx_fee= Incentives.transactions_fee(bc)
                    m.balance += tx_fee # add transaction fees to balance


    def transactions_fee(bc):
        fee=0
        for tx in  bc.transactions:
            fee += tx.fee
        return fee
