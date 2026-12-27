screened, referred, verified_ref, verified_pass = 403,19,17,20
print(f"Verified referrals {verified_ref/referred:.2%}; verified passes {verified_pass/(screened-referred):.2%}")
print(f"Sensitivity in 37 verified records {14/15:.2%}; specificity {19/22:.2%}")
print(f"Direct screening cost USD {55478.92/12.80/screened:.2f} per child")
