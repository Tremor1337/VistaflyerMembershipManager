class Member:
    """Base class for all Vistaflyer memberships."""
    def __init__(self, member_name, earned_miles):
        """Initialize a new Vistaflyer member with name and miles."""
        self.name = member_name  # Member's name
        self.miles = earned_miles  # Miles earned by the member
        self.discount = 0.0  # Default discount rate for base membership

    def calculate_discount(self, cost):
        """Calculate the discount a member gets on a given price."""
        return cost * self.discount

    def get_earned_miles(self):
        """Return the total miles earned by the member."""
        return self.miles

    def set_earned_miles(self, earned_miles):
        """Set or update the miles earned by the member."""
        self.miles = earned_miles

    def get_discount(self):
        """Return the discount rate applicable to the member."""
        return self.discount

    def benefits_description(self):
        """Return a string describing the benefits of this membership."""
        return "General member with standard benefits."

class Basic(Member):
    """Derived class for Basic membership with specific benefits."""
    def __init__(self, member_name, earned_miles):
        super().__init__(member_name, earned_miles)
        self.discount = 0.10  # 10% discount for Basic members

    def benefits_description(self):
        return "10% discount on all services."

class Silver(Member):
    """Derived class for Elite Silver membership with enhanced benefits."""
    def __init__(self, member_name, earned_miles):
        super().__init__(member_name, earned_miles)
        self.discount = 0.20  # 20% discount for Elite Silver members

    def benefits_description(self):
        return "20% discount on all services and priority boarding."

class Gold(Member):
    """Derived class for Elite Gold membership with maximum benefits."""
    def __init__(self, member_name, earned_miles):
        super().__init__(member_name, earned_miles)
        self.discount = 0.30  # 30% discount for Elite Gold members

    def benefits_description(self):
        return "30% discount on all services, priority boarding, and access to exclusive lounges."
