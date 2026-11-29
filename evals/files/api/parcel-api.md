# Parcel API 1.0 (synthetic)

This fictional API manages deliveries. A parcel has an ID, destination, state,
and revision. States are draft, booked, delivered, and cancelled.

`createParcel(destination)` creates a draft at revision 1. The destination must
contain a postal code. `changeDestination(id, destination, expectedRevision)`
works only for a draft. It increments the revision on success. A revision
mismatch returns Conflict and leaves the parcel unchanged.

`bookParcel(id, expectedRevision)` changes a draft to booked and increments its
revision. Booking returns a tracking code. Only booked parcels have tracking
codes. `cancelParcel(id, expectedRevision)` changes a draft or booked parcel to
cancelled and increments its revision. Delivered parcels cannot be cancelled.
A carrier callback marks a booked parcel delivered and increments its revision.

`getParcel(id)` returns the current parcel and revision. Reads require the
parcels:read permission; all mutation calls require parcels:write. A revision
check does not grant permission. Missing IDs return NotFound. Carrier callback
authentication is outside this reference's scope.
